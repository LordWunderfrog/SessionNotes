# SessionNotes
Pipeline for transcribing and summarising TTRPG session notes

This is a self-contained app which doesn't use any cloud-based LLMs or AI processing.

It's designed to work hand in hand with the Discord bot, Clyde.
Clyde is a bot who joins discord group calls and saves each user's audio input as a .flac file.
These files should be named after the speaker, eg. "Aran.flac".
The files for each call should live in their own directory, eg "Session_1/Aran.flac,Svenja.flac[...]"

The program uses AI transcription to get a full timestamped transcript for each speaker without the need for diarization.
Once the individual transcripts are complete, the system merges them into a master transcript based on the timestamps to represent an accurate flow of conversation.

The final step is processing this master transcript through a local LLM to summarize key events and create automated session notes, highlighting important events, details, and character moments.