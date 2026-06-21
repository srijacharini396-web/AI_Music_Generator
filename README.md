# AI Music Generator 🎵

An AI-based Music Generator built using Python, TensorFlow, and Music21 that learns patterns from MIDI files and generates new musical sequences.

## Features

* Train a neural network on MIDI music datasets
* Extract musical notes and sequences
* Generate new music using a trained model
* Export generated music as MIDI files
* Built with Python and Machine Learning

## Technologies Used

* Python
* TensorFlow / Keras
* Music21
* NumPy

## Project Structure

```
AI_Music_Generator/
│
├── dataset/                 # MIDI dataset files
├── scripts/
│   ├── extract_notes.py
│   └── prepare_sequences.py
├── Ai_music_generator.py    # Main music generation script
├── main.py
├── .gitignore
└── README.md
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/srijacharini396-web/AI_Music_Generator.git
cd AI_Music_Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install tensorflow music21 numpy
```

### 4. Run the Project

```bash
python Ai_music_generator.py
```

## Future Improvements

* Generate multi-instrument music
* Add a web interface using Flask or Streamlit
* Support different music genres
* Improve model accuracy with larger datasets

## Author

**Alampally Srija Charini**
B.Tech – Computer Science and Machine Learning (AI & ML)
