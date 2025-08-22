#!/usr/bin/env python3
"""
Macro Player Module
Handles playback of recorded macros
"""

import time
import threading
from pynput import keyboard, mouse
from pynput.keyboard import Key, KeyCode
import pyautogui

class MacroPlayer:
    def __init__(self):
        self.is_playing = False
        self.stop_requested = False
        self.current_thread = None
        
        # Initialize controllers
        self.keyboard_controller = keyboard.Controller()
        self.mouse_controller = mouse.Controller()
        
        # Key mapping for special keys
        self.key_mapping = {
            'ctrl': Key.ctrl,
            'shift': Key.shift,
            'alt': Key.alt,
            'tab': Key.tab,
            'enter': Key.enter,
            'space': Key.space,
            'backspace': Key.backspace,
            'delete': Key.delete,
            'escape': Key.escape,
            'up': Key.up,
            'down': Key.down,
            'left': Key.left,
            'right': Key.right,
            'home': Key.home,
            'end': Key.end,
            'page_up': Key.page_up,
            'page_down': Key.page_down,
            'f1': Key.f1,
            'f2': Key.f2,
            'f3': Key.f3,
            'f4': Key.f4,
            'f5': Key.f5,
            'f6': Key.f6,
            'f7': Key.f7,
            'f8': Key.f8,
            'f9': Key.f9,
            'f10': Key.f10,
            'f11': Key.f11,
            'f12': Key.f12,
        }
        
        # Mouse button mapping
        self.mouse_button_mapping = {
            'left': mouse.Button.left,
            'right': mouse.Button.right,
            'middle': mouse.Button.middle,
        }
    
    def play_macro(self, macro_events, speed=1.0, loop_count=1):
        """Play a macro with the given events"""
        if self.is_playing:
            return
        
        self.is_playing = True
        self.stop_requested = False
        
        # Start playback in separate thread
        self.current_thread = threading.Thread(
            target=self._play_macro_thread,
            args=(macro_events, speed, loop_count)
        )
        self.current_thread.daemon = True
        self.current_thread.start()
    
    def _play_macro_thread(self, macro_events, speed, loop_count):
        """Play macro in background thread"""
        try:
            for loop in range(loop_count):
                if self.stop_requested:
                    break
                
                print(f"Playing macro loop {loop + 1}/{loop_count}")
                
                for i, event in enumerate(macro_events):
                    if self.stop_requested:
                        break
                    
                    # Apply speed multiplier to delays
                    delay = event.get('delay', 0) / speed
                    if delay > 0:
                        time.sleep(delay)
                    
                    # Execute the event
                    self._execute_event(event)
                    
                    # Progress indicator
                    if i % 10 == 0:
                        progress = (i / len(macro_events)) * 100
                        print(f"Progress: {progress:.1f}%")
                
                if loop < loop_count - 1 and not self.stop_requested:
                    print("Loop completed, starting next iteration...")
                    time.sleep(1)  # Brief pause between loops
            
            print("Macro playback completed")
            
        except Exception as e:
            print(f"Error during macro playback: {e}")
        finally:
            self.is_playing = False
    
    def _execute_event(self, event):
        """Execute a single macro event"""
        try:
            event_type = event.get('type')
            
            if event_type == 'key':
                self._execute_key_event(event)
            elif event_type == 'mouse':
                self._execute_mouse_event(event)
            elif event_type == 'mouse_move':
                self._execute_mouse_move_event(event)
            elif event_type == 'mouse_scroll':
                self._execute_mouse_scroll_event(event)
            else:
                print(f"Unknown event type: {event_type}")
                
        except Exception as e:
            print(f"Error executing event {event}: {e}")
    
    def _execute_key_event(self, event):
        """Execute a keyboard event"""
        action = event.get('action')
        key_name = event.get('key')
        
        # Convert key name to Key object
        key = self._get_key_object(key_name)
        
        if action == 'press':
            self.keyboard_controller.press(key)
        elif action == 'release':
            self.keyboard_controller.release(key)
    
    def _execute_mouse_event(self, event):
        """Execute a mouse event"""
        action = event.get('action')
        button_name = event.get('button')
        position = event.get('position', (0, 0))
        
        # Move mouse to position first
        if position != (0, 0):
            pyautogui.moveTo(position[0], position[1])
        
        # Convert button name to Button object
        button = self._get_mouse_button_object(button_name)
        
        if action == 'press':
            self.mouse_controller.press(button)
        elif action == 'release':
            self.mouse_controller.release(button)
    
    def _execute_mouse_move_event(self, event):
        """Execute a mouse movement event"""
        position = event.get('position', (0, 0))
        if position != (0, 0):
            pyautogui.moveTo(position[0], position[1])
    
    def _execute_mouse_scroll_event(self, event):
        """Execute a mouse scroll event"""
        scroll = event.get('scroll', (0, 0))
        if scroll != (0, 0):
            pyautogui.scroll(int(scroll[1]))  # Vertical scroll
    
    def _get_key_object(self, key_name):
        """Convert key name string to Key object"""
        if key_name in self.key_mapping:
            return self.key_mapping[key_name]
        
        # Try to create KeyCode from character
        if len(key_name) == 1:
            return KeyCode.from_char(key_name)
        
        # Try to parse as KeyCode with virtual key
        if key_name.startswith('KeyCode(') and key_name.endswith(')'):
            try:
                vk = int(key_name[8:-1])
                return KeyCode(vk)
            except ValueError:
                pass
        
        # Fallback to string representation
        print(f"Warning: Unknown key '{key_name}', using string representation")
        return key_name
    
    def _get_mouse_button_object(self, button_name):
        """Convert mouse button name string to Button object"""
        if button_name in self.mouse_button_mapping:
            return self.mouse_button_mapping[button_name]
        
        # Try to parse as Button object
        if button_name.startswith('Button.'):
            try:
                return getattr(mouse.Button, button_name[7:])
            except AttributeError:
                pass
        
        # Fallback to left button
        print(f"Warning: Unknown mouse button '{button_name}', using left button")
        return mouse.Button.left
    
    def stop_playback(self):
        """Stop current macro playback"""
        if self.is_playing:
            self.stop_requested = True
            print("Stopping macro playback...")
            
            # Wait for thread to finish
            if self.current_thread and self.current_thread.is_alive():
                self.current_thread.join(timeout=2.0)
            
            self.is_playing = False
            print("Macro playback stopped")
    
    def is_active(self):
        """Check if playback is currently active"""
        return self.is_playing
    
    def get_playback_status(self):
        """Get current playback status"""
        return {
            'is_playing': self.is_playing,
            'stop_requested': self.stop_requested
        }

# Test function
if __name__ == "__main__":
    # Create a simple test macro
    test_macro = [
        {'type': 'key', 'action': 'press', 'key': 'h', 'delay': 0.1},
        {'type': 'key', 'action': 'release', 'key': 'h', 'delay': 0.1},
        {'type': 'key', 'action': 'press', 'key': 'e', 'delay': 0.1},
        {'type': 'key', 'action': 'release', 'key': 'e', 'delay': 0.1},
        {'type': 'key', 'action': 'press', 'key': 'l', 'delay': 0.1},
        {'type': 'key', 'action': 'release', 'key': 'l', 'delay': 0.1},
        {'type': 'key', 'action': 'press', 'key': 'l', 'delay': 0.1},
        {'type': 'key', 'action': 'release', 'key': 'l', 'delay': 0.1},
        {'type': 'key', 'action': 'press', 'key': 'o', 'delay': 0.1},
        {'type': 'key', 'action': 'release', 'key': 'o', 'delay': 0.1},
    ]
    
    player = MacroPlayer()
    
    print("Test macro will type 'hello' in 3 seconds...")
    print("Make sure you have a text editor focused!")
    time.sleep(3)
    
    print("Playing test macro...")
    player.play_macro(test_macro, speed=2.0)
    
    # Wait for completion
    while player.is_active():
        time.sleep(0.1)
    
    print("Test completed!")