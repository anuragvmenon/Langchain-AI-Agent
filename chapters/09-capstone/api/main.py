import asyncio
from agent import QueueCallbackHandler, agent_executor
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def token_generator(content: str, streamer: QueueCallbackHandler):
    # Start the agent in the background
    task = asyncio.create_task(agent_executor.invoke(content, streamer))
    
    try:
        while True:
            # We explicitly wait for the next token
            token = await streamer.queue.get()
            
            if token == "<<DONE>>":
                break
            
            # Send the token to the browser
            yield token
            
            # Small delay to ensure smooth streaming
            await asyncio.sleep(0.01)
            
    except Exception as e:
        yield f"Server Error: {e}"
    finally:
        await task

@app.post("/invoke")
async def invoke(content: str):
    queue = asyncio.Queue()
    streamer = QueueCallbackHandler(queue)
    return StreamingResponse(
        token_generator(content, streamer),
        media_type="text/plain"
    )