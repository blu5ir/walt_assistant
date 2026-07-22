// preload.js — Electron context bridge
// Exposes safe APIs from main process to renderer (React)
const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('walterBridge', {
  // Send a message to main process
  send: (channel, data) => {
    const allowed = ['walter:minimize', 'walter:close', 'walter:toggle-tray'];
    if (allowed.includes(channel)) ipcRenderer.send(channel, data);
  },
  // Receive from main process
  on: (channel, callback) => {
    ipcRenderer.on(channel, (_, ...args) => callback(...args));
  },
});
