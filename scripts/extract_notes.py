from music21 import corpus, note

# Load a Bach composition
song = corpus.parse('bach/bwv1.6.mxl')

notes = []

for element in song.flatten().notes:
    if isinstance(element, note.Note):
        notes.append(str(element.pitch))

print("Total Notes:", len(notes))

print("\nFirst 50 Notes:")

for n in notes[:50]:
    print(n)