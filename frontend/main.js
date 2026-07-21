import { app, BrowserWindow } from 'electron';
import path from 'path';

function createWindow() {
  const win = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
    },
    transparent: true,
    frame: false, // For glassmorphism/custom frame
  });

  win.loadURL('http://localhost:5173'); // Vite dev URL
}

app.whenReady().then(createWindow);
