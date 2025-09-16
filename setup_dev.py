#!/usr/bin/env python3
"""
Development environment setup script for SessionNotes
"""
import subprocess
import sys
import os

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("SessionNotes Development Environment Setup")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 10):
        print("⚠️  Warning: Python 3.10+ recommended for best compatibility")
    
    # Create virtual environment
    if not run_command("py -3.12 -m venv venv", "Creating virtual environment"):
        return False
    
    # Activate virtual environment (Windows)
    if os.name == 'nt':
        activate_cmd = "venv\\Scripts\\activate"
    else:
        activate_cmd = "source venv/bin/activate"
    
    print(f"\nTo activate the virtual environment, run:")
    print(f"  {activate_cmd}")
    
    # Install requirements
    pip_cmd = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip"):
        return False
    
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing requirements"):
        return False
    
    print("\n" + "=" * 50)
    print("Setup complete! Next steps:")
    print("1. Activate the virtual environment")
    print("2. Run: python test_whisper.py")
    print("3. Place test .flac files in the input/ folder")

if __name__ == "__main__":
    main()
