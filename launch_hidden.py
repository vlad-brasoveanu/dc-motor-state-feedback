"""
Hidden launcher for Motor DC UI
Runs the app without showing a terminal window
Works on both Windows and macOS
"""

import sys
import os
import subprocess
import platform

def launch_app():
    """Launch the Motor DC UI app in the background"""
    root_dir = os.path.dirname(os.path.abspath(__file__))
    
    if platform.system() == "Windows":
        # Windows: Use Popen with no window
        executable = os.path.join(root_dir, "dist", "MotorDC_UI", "MotorDC_UI.exe")
        if os.path.exists(executable):
            # Create process with no window on Windows
            subprocess.Popen(
                executable,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=0x08000000  # CREATE_NO_WINDOW
            )
        else:
            print(f"Error: Executable not found at {executable}")
            sys.exit(1)
    
    elif platform.system() == "Darwin":
        # macOS: Use subprocess.Popen in background
        executable = os.path.join(root_dir, "dist", "MotorDC_UI", "MotorDC_UI")
        if os.path.exists(executable):
            subprocess.Popen(
                executable,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )
        else:
            print(f"Error: Executable not found at {executable}")
            sys.exit(1)
    
    else:
        print(f"Unsupported platform: {platform.system()}")
        sys.exit(1)

if __name__ == "__main__":
    launch_app()
