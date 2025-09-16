#!/usr/bin/env python3
"""
Test script for faster-whisper functionality
"""
import os
import sys
from pathlib import Path
import torch

def check_cuda():
    """Check CUDA availability"""
    print("CUDA Check:")
    print(f"  CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"  CUDA version: {torch.version.cuda}")
        print(f"  GPU count: {torch.cuda.device_count()}")
        for i in range(torch.cuda.device_count()):
            gpu_name = torch.cuda.get_device_name(i)
            gpu_memory = torch.cuda.get_device_properties(i).total_memory / 1024**3
            print(f"  GPU {i}: {gpu_name} ({gpu_memory:.1f} GB)")
    else:
        print("  Will use CPU for processing")
    print()

def test_faster_whisper():
    """Test faster-whisper with sample audio"""
    try:
        from faster_whisper import WhisperModel
        print("✓ faster-whisper imported successfully")
    except ImportError as e:
        print(f"✗ faster-whisper import failed: {e}")
        return False
    
    # Check for test files
    input_dir = Path("input")
    if not input_dir.exists():
        print("✗ input/ directory not found")
        return False
    
    flac_files = list(input_dir.glob("*.flac"))
    if not flac_files:
        print("✗ No .flac files found in input/ directory")
        print("  Please add some test .flac files to the input/ folder")
        return False
    
    print(f"Found {len(flac_files)} .flac files:")
    for file in flac_files:
        print(f"  - {file.name}")
    
    # Test with first file only
    test_file = flac_files[0]
    print(f"\nTesting with: {test_file.name}")
    
    try:
        # Initialize model (this will download if not present)
        print("Initializing Whisper model...")
        model = WhisperModel("medium.en", device="auto", compute_type="float16")
        print("✓ Model loaded successfully")
        
        # Transcribe with D&D context prompt
        print("Transcribing...")
        dnd_prompt = """This is a Dungeons and Dragons session recording. Characters: Nemeia, Caol, Aetheldar, Dulta, Gra, Merrow, Fionnghal, Ronan, Garguath. Important: The Sasanaigh, Eire"""
        
        # Limit to first 10 minutes for testing
        segments, info = model.transcribe(
            str(test_file), 
            language="en",
            beam_size=5, 
            initial_prompt=dnd_prompt,
            condition_on_previous_text=True,
            temperature=0
        )
        
        # Filter segments to first 10 minutes (600 seconds)
        segments = [seg for seg in segments if seg.start < 600]
        
        print(f"✓ Transcription completed")
        print(f"  Language: {info.language} (confidence: {info.language_probability:.2f})")
        print(f"  Duration: {info.duration:.2f} seconds")
        
        # Show all segments (not just first 3)
        print("\nFull transcription:")
        for segment in segments:
            print(f"  [{segment.start:.2f}s - {segment.end:.2f}s]: {segment.text}")
        
        return True
        
    except Exception as e:
        print(f"✗ Transcription failed: {e}")
        return False

def main():
    print("SessionNotes - faster-whisper Test")
    print("=" * 40)
    
    # Check CUDA
    check_cuda()
    
    # Test faster-whisper
    success = test_faster_whisper()
    
    if success:
        print("\n✓ faster-whisper test completed successfully!")
        print("Ready to proceed with the full pipeline.")
    else:
        print("\n✗ faster-whisper test failed.")
        print("Please check the error messages above.")

if __name__ == "__main__":
    main()
