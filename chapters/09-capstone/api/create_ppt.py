from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # Helper function to add a slide
    def add_slide(title_text, content_text):
        slide_layout = prs.slide_layouts[1] # Bullet layout
        slide = prs.slides.add_slide(slide_layout)
        
        # Set Title
        title = slide.shapes.title
        title.text = title_text
        
        # Set Content
        content = slide.placeholders[1]
        content.text = content_text

    # --- SLIDE 1: Title ---
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "LangChain AI Agent App"
    subtitle.text = "A Full-Stack Streaming AI Application\nUsing Google Gemini & FastAPI"

    # --- SLIDE 2: Project Overview ---
    add_slide("Project Overview",
              "• Objective: Build a responsive, intelligent chat app.\n"
              "• The Solution: Full-stack app with Python backend and React frontend.\n"
              "• Key Capabilities:\n"
              "    - Integration with Google Gemini Pro.\n"
              "    - Real-time text streaming (Token-by-Token).\n"
              "    - Modern, responsive UI.")

    # --- SLIDE 3: Architecture ---
    add_slide("High-Level Architecture",
              "1. Frontend (The Face): Next.js & React.\n"
              "2. Backend (The Brain): FastAPI & Python.\n"
              "3. AI Engine (The Core): LangChain & Google Gemini.\n\n"
              "Data Flow:\n"
              "User Input -> React -> FastAPI -> LangChain -> Gemini -> Stream -> User")

    # --- SLIDE 4: Tech Stack ---
    add_slide("Technology Stack",
              "• AI Model: Google Gemini Pro\n"
              "• Framework: LangChain (Python)\n"
              "• Backend API: FastAPI\n"
              "• Frontend: React 18 & Next.js\n"
              "• Async Processing: Python asyncio")

    # --- SLIDE 5: Backend - The Brain (agent.py) ---
    add_slide("Backend Logic: agent.py",
              "• Initialization: Sets up connection to Google Gemini.\n"
              "• Prompt Engineering: Defines system persona ('Helpful Assistant').\n"
              "• QueueCallbackHandler: \n"
              "    - Intercepts tokens as they are generated.\n"
              "    - Pushes tokens to an async queue immediately.\n"
              "    - Handles errors and completion signals.")

    # --- SLIDE 6: Backend - The Server (main.py) ---
    add_slide("Backend Server: main.py",
              "• FastAPI Framework: High-performance web server.\n"
              "• CORS Middleware: Enables secure communication between ports 3000 and 8000.\n"
              "• Token Generator: Yields data chunks to the client in real-time.\n"
              "• /invoke Endpoint: Manages the POST request and response stream.")

    # --- SLIDE 7: Frontend - The UI (TextArea.tsx) ---
    add_slide("Frontend UI: TextArea.tsx",
              "• State Management: Uses React useState for chat history.\n"
              "• Fetch API: Sends asynchronous POST requests to backend.\n"
              "• TextDecoder: Decodes binary stream data into readable text.\n"
              "• Immutable Updates: Prevents text duplication bugs by creating state copies.")

    # --- SLIDE 8: Challenges & Solutions ---
    add_slide("Challenges & Solutions",
              "• Challenge: Real-Time Latency\n"
              "  -> Solution: Async Streaming (Immediate feedback vs 5s wait).\n\n"
              "• Challenge: React Strict Mode Duplication\n"
              "  -> Solution: Implemented safe, immutable state updates.\n\n"
              "• Challenge: API Configuration\n"
              "  -> Solution: robust environment handling for Google Keys.")

    # --- SLIDE 9: Conclusion ---
    add_slide("Conclusion & Future Steps",
              "• Summary: Fully functional, streaming AI Agent deployed locally.\n"
              "• Future Roadmap:\n"
              "    - Re-integrate Search Tools.\n"
              "    - Add Persistent Database.\n"
              "    - Deploy to Cloud (Vercel/Render).")

    # Save
    prs.save('LangChain_Agent_Presentation.pptx')
    print("Presentation saved successfully as 'LangChain_Agent_Presentation.pptx'")

if __name__ == "__main__":
    create_presentation()