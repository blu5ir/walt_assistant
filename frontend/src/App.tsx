import React, { useState, useEffect } from 'react';
import { Canvas } from '@react-three/fiber';
import { HologramAvatar } from './components/Avatar/HologramAvatar';
import { useWalterChat } from './hooks/useWalterChat';

export default function Dashboard() {
  const [thinking, setThinking] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const [inputText, setInputText] = useState("");

  const { messages, isProcessing, error, sendMessage } = useWalterChat();

  // Sync animation states with processing state
  useEffect(() => {
    if (isProcessing) {
      setThinking(true);
      setSpeaking(false);
    } else {
      setThinking(false);
      // Brief "speaking" phase when processing stops to simulate answering
      setSpeaking(true);
      const timer = setTimeout(() => setSpeaking(false), 4000);
      return () => clearTimeout(timer);
    }
  }, [isProcessing]);

  return (
    <div className="h-screen w-screen bg-black overflow-hidden flex font-sans">
      {/* SIDEBAR */}
      <div className="w-1/4 bg-purple-900/10 border-r border-purple-500/30 backdrop-blur-md p-6 flex flex-col justify-between">
        <div className="space-y-8">
            <h1 className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-cyan-400">
                WALTER.AI
            </h1>
            <nav className="space-y-4 flex flex-col items-start">
                <button className="text-purple-300 hover:text-white transition">System Monitor</button>
                <button className="text-purple-300 hover:text-white transition">Task Planner</button>
                <button className="text-purple-300 hover:text-white transition">Memory</button>
            </nav>
        </div>
        <div className="bg-purple-950/30 rounded-xl p-4 border border-purple-500/20">
            <p className="text-xs text-purple-400 uppercase tracking-widest mb-1">State</p>
            <p className="text-sm">{error ? <span className="text-red-400">{error}</span> : (isProcessing ? "Processing..." : "Idle")}</p>
        </div>
      </div>

      {/* MAIN VIEWPORT */}
      <div className="flex-1 flex flex-col relative">
          <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-purple-900/20 via-black to-black pointer-events-none" />

          {/* CHAT LOG */}
          <div className="absolute top-4 right-4 z-10 w-96 rounded-xl bg-purple-950/20 border border-purple-500/30 p-4 max-h-[50vh] overflow-y-auto backdrop-blur-sm flex flex-col gap-2">
              {messages.length === 0 && <span className="text-purple-500/50 text-sm italic">No active operations...</span>}
              {messages.map((m, i) => (
                  <div key={i} className={`p-2 rounded-lg text-sm ${m.role === 'user' ? 'bg-purple-800/20 self-end border border-purple-500/10' : 'bg-cyan-900/10 border-l border-cyan-500/50 self-start'}`}>
                      <strong className="text-xs text-purple-400 opacity-70 block mb-1 uppercase tracking-widest">{m.role}</strong>
                      <span className="whitespace-pre-wrap">{m.content}</span>
                  </div>
              ))}
          </div>

          {/* 3D AVATAR CANVAS */}
          <div className="flex-1 cursor-grab active:cursor-grabbing">
              <Canvas camera={{ position: [0, 0, 8] }}>
                  <HologramAvatar thinking={thinking} speaking={speaking} />
              </Canvas>
          </div>

          {/* INPUT / CONVERSATION */}
          <div className="h-40 bg-black/40 backdrop-blur-xl border-t border-purple-500/30 p-6 flex flex-col gap-4">
              <input
                  type="text"
                  placeholder="Ask an operating system command..."
                  value={inputText}
                  onChange={(e) => setInputText(e.target.value)}
                  className="w-full bg-purple-950/20 border border-purple-500/30 rounded-lg p-3 text-white placeholder-purple-600 focus:outline-none focus:ring-2 focus:ring-cyan-500 transition"
                  onKeyDown={async (e) => {
                      if (e.key === 'Enter' && !isProcessing && inputText.trim()) {
                          const text = inputText;
                          setInputText("");
                          await sendMessage(text);
                      }
                  }}
                  disabled={isProcessing}
              />
              <div className="flex justify-between items-center text-xs text-purple-500 uppercase tracking-widest">
                  <span>{isProcessing ? "Analyzing Intent..." : "Listener Active (Wake: 'Walter')"}</span>
                  <span>CPU 12% | GPU 4%</span>
              </div>
          </div>
      </div>
    </div>
  );
}
