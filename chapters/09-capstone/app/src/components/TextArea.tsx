"use client";
import { useEffect, useRef, useState } from "react";
import { ChatOutput } from "@/types";

const TextArea = ({ setIsGenerating, isGenerating, setOutputs, outputs }: any) => {
  const [text, setText] = useState("");
  const textAreaRef = useRef<HTMLTextAreaElement>(null);

  const sendMessage = async (text: string) => {
    // 1. Create a simple output entry
    const newOutput: ChatOutput = {
      question: text,
      steps: [],
      result: { answer: "", tools_used: [] },
    };
    
    setOutputs((prev: any) => [...prev, newOutput]);
    setIsGenerating(true);

    try {
      const res = await fetch(`http://localhost:8000/invoke?content=${encodeURIComponent(text)}`, {
        method: "POST",
      });

      if (!res.body) return;
      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let done = false;

      while (!done) {
        const { value, done: doneReading } = await reader.read();
        done = doneReading;
        const chunk = decoder.decode(value, { stream: true });
        
        // 2. Safe Immutable Update (Fixes the 1010 duplication bug)
        setOutputs((prev: ChatOutput[]) => {
            const newHistory = [...prev];
            const lastIndex = newHistory.length - 1;
            
            // Create a COPY of the last message and its result object
            const lastMsg = { ...newHistory[lastIndex] };
            const lastResult = { ...lastMsg.result };
            
            // Append chunk to the copy, not the original
            lastResult.answer += chunk;
            lastMsg.result = lastResult;
            newHistory[lastIndex] = lastMsg;
            
            return newHistory;
        });
      }
    } catch (e) {
      console.error(e);
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="w-full flex items-center bg-gray-800 rounded border border-gray-600">
        <textarea
          ref={textAreaRef}
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
              if(e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  if (text.trim()) {
                    sendMessage(text);
                    setText("");
                  }
              }
          }}
          className="w-full p-3 bg-transparent min-h-20 focus:outline-none resize-none text-white"
          placeholder="Ask a question..."
        />
        <button 
            onClick={() => { if (text.trim()) { sendMessage(text); setText(""); } }} 
            className="p-2 text-[#09BDE1] font-bold hover:text-white transition-colors"
        >
             Send
        </button>
    </div>
  );
};

export default TextArea;