#!/usr/bin/env python3
"""
Macro Recorder - Record and playback keyboard and mouse movements
A cross-platform macro recording and playback tool
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import json
import time
import threading
from datetime import datetime
import os
import sys

# Import recording and playback modules
try:
    from recorder import MacroRecorder
    from player import MacroPlayer
except ImportError:
    print("Error: Required modules not found. Please ensure all files are in the same directory.")
    sys.exit(1)

class MacroRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Macro Recorder")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Initialize recorder and player
        self.recorder = MacroRecorder()
        self.player = MacroPlayer()
        
        # Recording state
        self.is_recording = False
        self.is_playing = False
        self.current_macro = None
        self.macro_name = ""
        
        # Setup UI
        self.setup_ui()
        self.setup_bindings()
        
        # Update status
        self.update_status()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Macro Recorder", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Macro name input
        ttk.Label(main_frame, text="Macro Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(main_frame, width=30)
        self.name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        self.name_entry.insert(0, f"Macro_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        
        # Control buttons frame
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=2, column=0, columnspan=3, pady=20)
        
        # Record button
        self.record_btn = ttk.Button(control_frame, text="🔴 Start Recording", 
                                   command=self.toggle_recording, style="Record.TButton")
        self.record_btn.pack(side=tk.LEFT, padx=5)
        
        # Play button
        self.play_btn = ttk.Button(control_frame, text="▶️ Play Macro", 
                                 command=self.play_macro, state=tk.DISABLED)
        self.play_btn.pack(side=tk.LEFT, padx=5)
        
        # Stop button
        self.stop_btn = ttk.Button(control_frame, text="⏹️ Stop", 
                                 command=self.stop_playback, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        # File operations frame
        file_frame = ttk.Frame(main_frame)
        file_frame.grid(row=3, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        ttk.Button(file_frame, text="💾 Save Macro", command=self.save_macro).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="📂 Load Macro", command=self.load_macro).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="🗑️ Clear Macro", command=self.clear_macro).pack(side=tk.LEFT, padx=5)
        
        # Playback settings frame
        settings_frame = ttk.LabelFrame(main_frame, text="Playback Settings", padding="10")
        settings_frame.grid(row=4, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        # Speed control
        ttk.Label(settings_frame, text="Playback Speed:").grid(row=0, column=0, sticky=tk.W)
        self.speed_var = tk.DoubleVar(value=1.0)
        speed_scale = ttk.Scale(settings_frame, from_=0.1, to=5.0, variable=self.speed_var, 
                               orient=tk.HORIZONTAL, length=200)
        speed_scale.grid(row=0, column=1, padx=(10, 0))
        ttk.Label(settings_frame, textvariable=self.speed_var).grid(row=0, column=2, padx=(5, 0))
        
        # Loop control
        self.loop_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(settings_frame, text="Loop Playback", variable=self.loop_var).grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        
        # Loop count
        ttk.Label(settings_frame, text="Loop Count:").grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(10, 0))
        self.loop_count_var = tk.IntVar(value=1)
        loop_spinbox = ttk.Spinbox(settings_frame, from_=1, to=100, textvariable=self.loop_count_var, width=10)
        loop_spinbox.grid(row=1, column=2, padx=(10, 0), pady=(10, 0))
        
        # Macro info and preview
        info_frame = ttk.LabelFrame(main_frame, text="Macro Information", padding="10")
        info_frame.grid(row=5, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E, tk.N, tk.S))
        info_frame.columnconfigure(0, weight=1)
        info_frame.rowconfigure(0, weight=1)
        
        # Macro preview text
        self.preview_text = scrolledtext.ScrolledText(info_frame, height=8, width=80)
        self.preview_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Configure styles
        style = ttk.Style()
        style.configure("Record.TButton", background="red")
    
    def setup_bindings(self):
        """Setup keyboard shortcuts and bindings"""
        self.root.bind('<Control-r>', lambda e: self.toggle_recording())
        self.root.bind('<Control-p>', lambda e: self.play_macro())
        self.root.bind('<Control-s>', lambda e: self.save_macro())
        self.root.bind('<Control-o>', lambda e: self.load_macro())
        self.root.bind('<Escape>', lambda e: self.stop_playback())
    
    def toggle_recording(self):
        """Toggle recording on/off"""
        if not self.is_recording:
            self.start_recording()
        else:
            self.stop_recording()
    
    def start_recording(self):
        """Start recording macro"""
        if not self.macro_name.strip():
            messagebox.showerror("Error", "Please enter a macro name")
            return
        
        self.is_recording = True
        self.record_btn.config(text="⏹️ Stop Recording")
        self.play_btn.config(state=tk.DISABLED)
        self.status_var.set("Recording... Press Ctrl+Shift+Q to stop")
        
        # Start recording in separate thread
        self.recording_thread = threading.Thread(target=self.record_macro)
        self.recording_thread.daemon = True
        self.recording_thread.start()
    
    def stop_recording(self):
        """Stop recording macro"""
        if self.is_recording:
            self.recorder.stop_recording()
            self.is_recording = False
            self.record_btn.config(text="🔴 Start Recording")
            self.play_btn.config(state=tk.NORMAL)
            self.status_var.set("Recording stopped")
            
            # Get recorded macro
            self.current_macro = self.recorder.get_macro()
            self.update_preview()
    
    def record_macro(self):
        """Record macro in background thread"""
        try:
            self.recorder.start_recording()
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Recording Error", str(e)))
            self.root.after(0, self.stop_recording)
    
    def play_macro(self):
        """Play the recorded macro"""
        if not self.current_macro:
            messagebox.showerror("Error", "No macro to play")
            return
        
        if self.is_playing:
            return
        
        self.is_playing = True
        self.play_btn.config(state=tk.DISABLED)
        self.record_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_var.set("Playing macro...")
        
        # Start playback in separate thread
        playback_thread = threading.Thread(target=self.play_macro_thread)
        playback_thread.daemon = True
        playback_thread.start()
    
    def play_macro_thread(self):
        """Play macro in background thread"""
        try:
            speed = self.speed_var.get()
            loop = self.loop_var.get()
            loop_count = self.loop_count_var.get() if loop else 1
            
            self.player.play_macro(self.current_macro, speed, loop_count)
            
            # Update UI when done
            self.root.after(0, self.playback_finished)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Playback Error", str(e)))
            self.root.after(0, self.playback_finished)
    
    def stop_playback(self):
        """Stop macro playback"""
        if self.is_playing:
            self.player.stop_playback()
            self.playback_finished()
    
    def playback_finished(self):
        """Called when playback finishes"""
        self.is_playing = False
        self.play_btn.config(state=tk.NORMAL)
        self.record_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_var.set("Playback finished")
    
    def save_macro(self):
        """Save macro to file"""
        if not self.current_macro:
            messagebox.showerror("Error", "No macro to save")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Save Macro"
        )
        
        if filename:
            try:
                macro_data = {
                    "name": self.macro_name,
                    "created": datetime.now().isoformat(),
                    "events": self.current_macro
                }
                
                with open(filename, 'w') as f:
                    json.dump(macro_data, f, indent=2)
                
                messagebox.showinfo("Success", f"Macro saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save macro: {str(e)}")
    
    def load_macro(self):
        """Load macro from file"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Load Macro"
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    macro_data = json.load(f)
                
                self.current_macro = macro_data["events"]
                self.macro_name = macro_data.get("name", "Loaded Macro")
                self.name_entry.delete(0, tk.END)
                self.name_entry.insert(0, self.macro_name)
                
                self.update_preview()
                self.play_btn.config(state=tk.NORMAL)
                messagebox.showinfo("Success", f"Macro loaded from {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load macro: {str(e)}")
    
    def clear_macro(self):
        """Clear current macro"""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear the current macro?"):
            self.current_macro = None
            self.play_btn.config(state=tk.DISABLED)
            self.update_preview()
            self.status_var.set("Macro cleared")
    
    def update_preview(self):
        """Update macro preview text"""
        self.preview_text.delete(1.0, tk.END)
        
        if not self.current_macro:
            self.preview_text.insert(tk.END, "No macro recorded yet.\n\n")
            self.preview_text.insert(tk.END, "Instructions:\n")
            self.preview_text.insert(tk.END, "1. Enter a macro name\n")
            self.preview_text.insert(tk.END, "2. Click 'Start Recording'\n")
            self.preview_text.insert(tk.END, "3. Perform your actions\n")
            self.preview_text.insert(tk.END, "4. Click 'Stop Recording'\n")
            self.preview_text.insert(tk.END, "5. Use 'Play Macro' to replay\n\n")
            self.preview_text.insert(tk.END, "Keyboard Shortcuts:\n")
            self.preview_text.insert(tk.END, "Ctrl+R: Start/Stop Recording\n")
            self.preview_text.insert(tk.END, "Ctrl+P: Play Macro\n")
            self.preview_text.insert(tk.END, "Ctrl+S: Save Macro\n")
            self.preview_text.insert(tk.END, "Ctrl+O: Load Macro\n")
            self.preview_text.insert(tk.END, "Escape: Stop Playback")
            return
        
        # Show macro statistics
        event_count = len(self.current_macro)
        duration = sum(event.get('delay', 0) for event in self.current_macro)
        
        self.preview_text.insert(tk.END, f"Macro: {self.macro_name}\n")
        self.preview_text.insert(tk.END, f"Events: {event_count}\n")
        self.preview_text.insert(tk.END, f"Duration: {duration:.2f}s\n\n")
        
        # Show first few events as preview
        self.preview_text.insert(tk.END, "Preview (first 10 events):\n")
        for i, event in enumerate(self.current_macro[:10]):
            event_type = event.get('type', 'unknown')
            if event_type == 'key':
                key = event.get('key', 'unknown')
                action = event.get('action', 'unknown')
                self.preview_text.insert(tk.END, f"{i+1}. Key {action}: {key}\n")
            elif event_type == 'mouse':
                button = event.get('button', 'unknown')
                action = event.get('action', 'unknown')
                x, y = event.get('position', (0, 0))
                self.preview_text.insert(tk.END, f"{i+1}. Mouse {action}: {button} at ({x}, {y})\n")
            elif event_type == 'delay':
                delay = event.get('delay', 0)
                self.preview_text.insert(tk.END, f"{i+1}. Delay: {delay:.3f}s\n")
        
        if event_count > 10:
            self.preview_text.insert(tk.END, f"... and {event_count - 10} more events")
    
    def update_status(self):
        """Update status bar"""
        if self.is_recording:
            self.status_var.set("Recording... Press Ctrl+Shift+Q to stop")
        elif self.is_playing:
            self.status_var.set("Playing macro...")
        else:
            if self.current_macro:
                event_count = len(self.current_macro)
                self.status_var.set(f"Ready - Macro with {event_count} events loaded")
            else:
                self.status_var.set("Ready - No macro loaded")
        
        # Update every 100ms
        self.root.after(100, self.update_status)
    
    def on_closing(self):
        """Handle application closing"""
        if self.is_recording:
            self.stop_recording()
        if self.is_playing:
            self.stop_playback()
        self.root.destroy()

def main():
    """Main application entry point"""
    root = tk.Tk()
    app = MacroRecorderApp(root)
    
    # Handle window closing
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    # Start the application
    root.mainloop()

if __name__ == "__main__":
    main()