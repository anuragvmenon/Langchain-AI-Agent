import asyncio
import aiohttp
import os
from langchain.callbacks.base import AsyncCallbackHandler
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import ConfigurableField
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import SecretStr

# --- KEYS ---
# I kept your keys here for the demo.
google_key = os.environ.get("GOOGLE_API_KEY", "AIzaSyAU-O9Iv9H3C-4Wm_avzFXk5YTLipylFvM")
serp_key = os.environ.get("SERPAPI_API_KEY", "1de47278cdaa4e95368708bf225d9d8f820664a3790f564976093311e4c49d09")
SERPAPI_API_KEY = SecretStr(serp_key)

# --- MODEL SETUP (UPDATED) ---
# We are using the model confirmed by your script
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0,
    google_api_key=SecretStr(google_key) if google_key else None,
).configurable_fields(
    callbacks=ConfigurableField(id="callbacks", name="callbacks")
)

# --- PROMPT ---
prompt = ChatPromptTemplate.from_messages([
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{instructions}\n\nUser Question: {input}"),
])

# --- MANUAL SEARCH (Safe Mode) ---
async def manual_search(query: str):
    """Searches Google and returns a string of results."""
    # Triggers for 2025/2026 data
    triggers = ["2024", "2025", "2026", "who", "what", "when", "news", "latest", "price", "ceo", "president", "winner"]
    should_search = any(t in query.lower() for t in triggers)
    
    if not should_search:
        return ""

    params = {
        "api_key": SERPAPI_API_KEY.get_secret_value(),
        "engine": "google",
        "q": query,
        "gl": "us",
        "hl": "en"
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get("https://serpapi.com/search", params=params) as response:
                if response.status != 200: return ""
                data = await response.json()
                
        results = data.get("organic_results", [])
        if not results: return ""
        
        text_results = "SEARCH RESULTS FROM GOOGLE:\n"
        for i, res in enumerate(results[:3]):
            text_results += f"- {res.get('title')}: {res.get('snippet')}\n"
        return text_results + "\n"
    except Exception:
        return ""

# --- STREAMING ---
class QueueCallbackHandler(AsyncCallbackHandler):
    def __init__(self, queue: asyncio.Queue):
        self.queue = queue
    async def on_llm_new_token(self, token: str, **kwargs) -> None:
        self.queue.put_nowait(token)

# --- EXECUTOR ---
class AgentExecutor:
    def __init__(self):
        self.chat_history = []
        self.chain = prompt | llm

    async def invoke(self, input: str, streamer: QueueCallbackHandler):
        try:
            # 1. Search First
            search_data = await manual_search(input)
            if search_data:
                streamer.queue.put_nowait("🔍 *Checking Google...*\n\n")

            # 2. Combine Search + Question
            full_instructions = (
                "You are a helpful assistant. "
                "Use the search results below to answer the user if relevant.\n"
                f"{search_data}"
            )

            # 3. Ask AI
            async for chunk in self.chain.astream(
                {"input": input, "chat_history": self.chat_history, "instructions": full_instructions},
                config={"callbacks": [streamer]}
            ):
                pass 
            
            # 4. Save History
            self.chat_history.append(HumanMessage(content=input))
            self.chat_history.append(AIMessage(content="[Answered]"))
            
        except Exception as e:
            print(f"Error: {e}")
            streamer.queue.put_nowait(f"Error: {e}")
        finally:
            streamer.queue.put_nowait("<<DONE>>")

agent_executor = AgentExecutor()