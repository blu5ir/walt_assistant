import React, { useState } from 'react';
import { Canvas } from '@react-three/fiber';
import { HologramAvatar } from './components/Avatar/HologramAvatar';

export default function Dashboard() {
  const [thinking, setThinking] = useState(false);
  const [speaking, setSpeaking] = useState(false);

  return (
    <div className="h-screen w-screen bg-black overflow-hidden flex font-sans">
      {/* SIDEBAR */}
      <div className="w-1/4 bg-purple-900/10 border-r border-purple-500/30 backdrop-blur-md p-6 flex flex-col justify-between">
        <div className="space-y-8">
            <h1 className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-cyan-400">
                WALTER.AI
            </h1>
            <nav className="space-y-4">
                <button className="text-purple-300 hover:text-white transition">System Monitor</button>
                <button className="text-purple-300 hover:text-white transition">Task Planner</button>
                <button className="text-purple-300 hover:text-white transition">Memory</button>
            </nav>
        </div>
        <div className="bg-purple-950/30 rounded-xl p-4 border border-purple-500/20">
            <p className="text-xs text-purple-400 uppercase tracking-widest">Model Loaded</p>
            <p className="text-sm">Qwen 3 8B (Local)</p>
        </div>
      </div>

      {/* MAIN VIEWPORT */}
      <div className="flex-1 flex flex-col relative">
          <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-purple-900/20 via-black to-black" />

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
                  className="w-full bg-purple-950/20 border border-purple-500/30 rounded-lg p-3 text-white placeholder-purple-600 focus:outline-none focus:ring-2 focus:ring-cyan-500 transition"
                  onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                          setThinking(true);
                          setTimeout(() => {setThinking(false); setSpeaking(true);}, 2000);
                          setTimeout(() => setSpeaking(false), 5000);
                      }
                  }}
              />
              <div className="flex justify-between items-center text-xs text-purple-500 uppercase tracking-widest">
                  <span>Listener Active (Wake: "Walter")</span>
                  <span>CPU 12% | GPU 4%</span>
              </div>
          </div>
      </div>
    </div>
  );
}
