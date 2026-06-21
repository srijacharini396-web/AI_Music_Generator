from music21 import corpus, note

# Load Bach composition
song = corpus.parse('bach/bwv1.6.mxl')

notes = []

# Extract notes
for element in song.flatten().notes:
    if isinstance(element, note.Note):
        notes.append(str(element.pitch))

print("Total notes:", len(notes))

# Create sequences
sequence_length = 20

network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    sequence_in = notes[i:i + sequence_length]
    sequence_out = notes[i + sequence_length]

    network_input.append(sequence_in)
    network_output.append(sequence_out)

print("Total training patterns:", len(network_input))

print("\nExample Input Sequence:")
print(network_input[0])

print("\nExpected Output:")
print(network_output[0])