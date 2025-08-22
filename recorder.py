#!/usr/bin/env python3
"""
Macro Recorder Module
Handles recording of keyboard and mouse events
"""

import time
from pynput import keyboard, mouse
from pynput.keyboard import Key, KeyCode
import threading

class MacroRecorder:
    def __init__(self):
        self.events = []
        self.start_time = None
        self.last_event_time = None
        self.is_recording = False
        
        # Initialize listeners
        self.keyboard_listener = None
        self.mouse_listener = None
        
        # Hotkey to stop recording (Ctrl+Shift+Q)
        self.stop_hotkey = {Key.ctrl, Key.shift, KeyCode.from_char('q')}
        self.pressed_keys = set()
    
    def start_recording(self):
        """Start recording macro events"""
        if self.is_recording:
            return
        
        self.events = []
        self.start_time = time.time()
        self.last_event_time = self.start_time
        self.is_recording = True
        self.pressed_keys = set()
        
        # Start keyboard listener
        self.keyboard_listener = keyboard.Listener(
            on_press=self._on_key_press,
            on_release=self._on_key_release
        )
        self.keyboard_listener.start()
        
        # Start mouse listener
        self.mouse_listener = mouse.Listener(
            on_click=self._on_mouse_click,
            on_move=self._on_mouse_move,
            on_scroll=self._on_mouse_scroll
        )
        self.mouse_listener.start()
        
        print("Recording started... Press Ctrl+Shift+Q to stop")
    
    def stop_recording(self):
        """Stop recording macro events"""
        if not self.is_recording:
            return
        
        self.is_recording = False
        
        # Stop listeners
        if self.keyboard_listener:
            self.keyboard_listener.stop()
            self.keyboard_listener = None
        
        if self.mouse_listener:
            self.mouse_listener.stop()
            self.mouse_listener = None
        
        print("Recording stopped")
    
    def _add_event(self, event_type, **kwargs):
        """Add an event to the macro with timing information"""
        if not self.is_recording:
            return
        
        current_time = time.time()
        delay = current_time - self.last_event_time if self.last_event_time else 0
        
        event = {
            'type': event_type,
            'delay': delay,
            'timestamp': current_time - self.start_time,
            **kwargs
        }
        
        self.events.append(event)
        self.last_event_time = current_time
    
    def _on_key_press(self, key):
        """Handle key press events"""
        if not self.is_recording:
            return False
        
        # Check for stop hotkey
        if key in self.stop_hotkey:
            self.pressed_keys.add(key)
            if self.stop_hotkey.issubset(self.pressed_keys):
                self.stop_recording()
                return False
        else:
            self.pressed_keys.add(key)
        
        # Record the key press
        if isinstance(key, Key):
            key_name = key.name
        elif isinstance(key, KeyCode):
            key_name = key.char if key.char else f"KeyCode({key.vk})"
        else:
            key_name = str(key)
        
        self._add_event('key', action='press', key=key_name)
        return True
    
    def _on_key_release(self, key):
        """Handle key release events"""
        if not self.is_recording:
            return False
        
        # Remove from pressed keys
        if key in self.pressed_keys:
            self.pressed_keys.discard(key)
        
        # Record the key release
        if isinstance(key, Key):
            key_name = key.name
        elif isinstance(key, KeyCode):
            key_name = key.char if key.char else f"KeyCode({key.vk})"
        else:
            key_name = str(key)
        
        self._add_event('key', action='release', key=key_name)
        return True
    
    def _on_mouse_click(self, x, y, button, pressed):
        """Handle mouse click events"""
        if not self.is_recording:
            return True
        
        action = 'press' if pressed else 'release'
        button_name = button.name if hasattr(button, 'name') else str(button)
        
        self._add_event('mouse', action=action, button=button_name, position=(x, y))
        return True
    
    def _on_mouse_move(self, x, y):
        """Handle mouse movement events"""
        if not self.is_recording:
            return True
        
        # Only record significant movements to avoid too many events
        if self.events and self.events[-1]['type'] == 'mouse_move':
            last_pos = self.events[-1]['position']
            if abs(x - last_pos[0]) < 5 and abs(y - last_pos[1]) < 5:
                return True
        
        self._add_event('mouse_move', position=(x, y))
        return True
    
    def _on_mouse_scroll(self, x, y, dx, dy):
        """Handle mouse scroll events"""
        if not self.is_recording:
            return True
        
        self._add_event('mouse_scroll', position=(x, y), scroll=(dx, dy))
        return True
    
    def get_macro(self):
        """Get the recorded macro events"""
        return self.events.copy()
    
    def get_macro_stats(self):
        """Get statistics about the recorded macro"""
        if not self.events:
            return {
                'event_count': 0,
                'duration': 0,
                'key_events': 0,
                'mouse_events': 0
            }
        
        key_events = sum(1 for e in self.events if e['type'] == 'key')
        mouse_events = sum(1 for e in self.events if e['type'].startswith('mouse'))
        duration = self.events[-1]['timestamp'] if self.events else 0
        
        return {
            'event_count': len(self.events),
            'duration': duration,
            'key_events': key_events,
            'mouse_events': mouse_events
        }
    
    def clear_macro(self):
        """Clear the recorded macro"""
        self.events = []
        self.start_time = None
        self.last_event_time = None
    
    def is_active(self):
        """Check if recording is currently active"""
        return self.is_recording

# Test function
if __name__ == "__main__":
    recorder = MacroRecorder()
    
    print("Starting test recording...")
    print("Press some keys and move the mouse, then press Ctrl+Shift+Q to stop")
    
    recorder.start_recording()
    
    try:
        # Keep the main thread alive
        while recorder.is_active():
            time.sleep(0.1)
    except KeyboardInterrupt:
        recorder.stop_recording()
    
    # Show recorded events
    events = recorder.get_macro()
    print(f"\nRecorded {len(events)} events:")
    for i, event in enumerate(events[:10]):  # Show first 10 events
        print(f"{i+1}: {event}")
    
    if len(events) > 10:
        print(f"... and {len(events) - 10} more events")