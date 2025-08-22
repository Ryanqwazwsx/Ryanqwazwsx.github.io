#!/usr/bin/env python3
"""
Test script for Macro Recorder
Run this to verify all components are working correctly
"""

import sys
import time

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import tkinter
        print("✅ tkinter - OK")
    except ImportError as e:
        print(f"❌ tkinter - FAILED: {e}")
        return False
    
    try:
        from pynput import keyboard, mouse
        print("✅ pynput - OK")
    except ImportError as e:
        print(f"❌ pynput - FAILED: {e}")
        return False
    
    try:
        import pyautogui
        print("✅ pyautogui - OK")
    except ImportError as e:
        print(f"❌ pyautogui - FAILED: {e}")
        return False
    
    try:
        from recorder import MacroRecorder
        print("✅ MacroRecorder - OK")
    except ImportError as e:
        print(f"❌ MacroRecorder - FAILED: {e}")
        return False
    
    try:
        from player import MacroPlayer
        print("✅ MacroPlayer - OK")
    except ImportError as e:
        print(f"❌ MacroPlayer - FAILED: {e}")
        return False
    
    return True

def test_recorder():
    """Test the recorder module"""
    print("\n🎯 Testing recorder...")
    
    try:
        from recorder import MacroRecorder
        recorder = MacroRecorder()
        print("✅ Recorder created successfully")
        
        # Test basic functionality
        recorder.clear_macro()
        print("✅ Clear macro - OK")
        
        stats = recorder.get_macro_stats()
        print(f"✅ Get stats - OK (Events: {stats['event_count']})")
        
        return True
    except Exception as e:
        print(f"❌ Recorder test failed: {e}")
        return False

def test_player():
    """Test the player module"""
    print("\n▶️ Testing player...")
    
    try:
        from player import MacroPlayer
        player = MacroPlayer()
        print("✅ Player created successfully")
        
        # Test basic functionality
        status = player.get_playback_status()
        print(f"✅ Get status - OK (Playing: {status['is_playing']})")
        
        return True
    except Exception as e:
        print(f"❌ Player test failed: {e}")
        return False

def test_gui_creation():
    """Test if the GUI can be created (without showing it)"""
    print("\n🖥️ Testing GUI creation...")
    
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Try to import the main app
        from macro_recorder import MacroRecorderApp
        app = MacroRecorderApp(root)
        print("✅ GUI created successfully")
        
        root.destroy()
        return True
    except Exception as e:
        print(f"❌ GUI test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Macro Recorder - Component Test")
    print("=" * 40)
    
    tests = [
        ("Imports", test_imports),
        ("Recorder", test_recorder),
        ("Player", test_player),
        ("GUI", test_gui_creation),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed! The macro recorder is ready to use.")
        print("\nTo launch the application, run:")
        print("python3 macro_recorder.py")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
        print("\nCommon solutions:")
        print("1. Install dependencies: pip3 install -r requirements.txt")
        print("2. Check Python version (3.7+ required)")
        print("3. Ensure all files are in the same directory")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)