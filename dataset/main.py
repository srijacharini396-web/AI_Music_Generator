import os
from music21 import converter, instrument, note, chord

# Folder containing MIDI files
dataset_path = "dataset"

# Get all MIDI files
midi_files = [f for f in os.listdir(dataset_path) if f.endswith(".mid")]

print("MIDI Files Found:")
print(midi_files)

# Read first MIDI file
first_file = os.path.join(dataset_path, midi_files[0])

print("\nReading:", first_file)

midi = converter.parse(first_file)

print("\nMIDI File Loaded Successfully!")