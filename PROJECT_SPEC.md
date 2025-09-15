# SessionNotes - Project Specification

## Project Overview
A standalone desktop application for transcribing and summarizing TTRPG session recordings from Discord bot audio files.

## Core Requirements

### Functionality
- **Input**: Audio files (.flac) from Discord bot "Clyde" organized by session folders
- **Processing**: 
  1. Individual speaker transcription using faster-whisper
  2. Timestamp-based transcript merging
  3. LLM-powered session summarization
- **Output**: Formatted session notes highlighting key events, character moments, and important details

### Technical Stack
- **Language**: Python
- **Packaging**: PyInstaller (single executable)
- **Transcription**: faster-whisper (Whisper Medium en model)
- **LLM**: Transformers + Llama 3.2 3B (local inference)
- **GUI**: TBD (likely tkinter or PyQt for simplicity)

### Hardware Requirements
- **Target GPU**: CUDA GPUs with 8GB VRAM
- **Fallback**: CPU processing
- **Storage**: ~5-10GB for bundled models and dependencies

### User Experience
- **Zero technical knowledge required**
- **No command line exposure**
- **No internet connection needed**
- **Drag-and-drop interface for session folders**
- **Detailed progress indicators for processing steps**
- **Clean, formatted output**

## File Structure
```
Session_1/
├── Aran.flac
├── Svenja.flac
├── DM.flac
└── ...
```

## Processing Pipeline
1. **Audio Input**: Load .flac files from session directory
2. **Transcription**: Process each speaker file individually with faster-whisper
3. **Timestamp Merging**: Combine transcripts chronologically
4. **Summarization**: Generate session notes using local LLM
5. **Output**: Save formatted notes to nicely formatted file

## Offline Requirements
- **Entirely offline operation**
- **No cloud APIs or external services**
- **All models bundled in executable**
- **No internet connectivity required**

## Packaging Strategy
- Single .exe file via PyInstaller
- Bundled CUDA libraries for GPU support
- Included model files (Whisper + Llama)
- Automatic GPU/CPU detection and fallback
- Cross-platform compatibility (Windows primary, Mac/Linux secondary)

## Quality Targets
- **Transcription Accuracy**: High (Whisper Medium quality)
- **Summarization Quality**: Narrative-focused, character-aware
- **Processing Speed**: Reasonable for typical session lengths (2-4 hours)
- **Memory Usage**: Optimized for 8GB VRAM constraint

## Success Criteria
- Users can process session audio without technical setup
- Output quality suitable for TTRPG session documentation
- Reliable operation across different hardware configurations
- Professional, polished user interface
