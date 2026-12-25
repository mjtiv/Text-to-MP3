# Text-to-MP3

A lightweight Python utility for converting `.txt` files into
`.mp3` audio files.

The utility is designed primarily for **Windows drag-and-drop use**
and supports both traditional and neural text-to-speech conversion.

Two versions are available:

- **Version 1.0:** Simple text-to-speech conversion using Google
  Text-to-Speech (gTTS).
- **Version 3.0 (Latest):** Neural text-to-speech conversion using
  Edge-TTS, featuring eight selectable narrator voices across
  four regional English accents.

Both versions automatically generate MP3 files in the same
directory as the original text file.

## Practical Application – AI-Assisted Audio Study Guides

Create personalized audio study guides from topic outlines,
tables of contents, or your own notes using an AI assistant
and Text-to-MP3 Version 3.0.

![Text-to-MP3 Version 3.0 Workflow](Text-to-MP3_Audio_Book_Infographic.png)

---

## Version 1.0 – Google Text-to-Speech

### How It Works

Example:

``` text
Chapter_1.txt
      ↓
Drag onto Convert_Text_to_Audio_1.0.py
      ↓
Chapter_1.mp3
```

The program will:

1.  Check that the input file is a `.txt` file.
2.  Read the text using UTF-8 encoding.
3.  Convert the text to speech using `gTTS`.
4.  Save the resulting MP3 beside the original text file.
5.  Display the location of the saved MP3.
6.  Display the approximate audio length of the MP3.

Version 1.0 uses gTTS for text-to-speech conversion and mutagen to read the duration of the generated MP3.

### Requirements

The script was written for **Python 3.10**.

Install the required packages from PowerShell or Command Prompt:

``` powershell
py -3.10 -m pip install gTTS
py -3.10 -m pip install mutagen
```

`sys` is part of the Python standard library and does not need to be
installed separately.

### Windows Drag-and-Drop

The easiest way to use the program on Windows is:

1.  Save or create a `.txt` file.
2.  Locate `Convert_Text_to_Audio_1.0.py`.
3.  Drag the `.txt` file onto the Python script.
4.  The program will start automatically.
5.  Wait for the MP3 conversion to finish.
6.  The resulting `.mp3` file will appear in the same location as the
    original `.txt` file.

The drag-and-drop behavior works because Windows passes the dropped
filename to the script as a command-line argument, which the program
reads using:

``` python
file = sys.argv[1]
```

### Example Output

``` text
Starting Program

Starting to Read File: D:\Text-to-MP3\Testing.txt
Done Reading File!

Converting Text to Speech
Done Converting Text to Speech

Saving to MP3
Done Saving File: D:\Text-to-MP3\Testing.mp3

MP3 Length: 0:03

Press Enter to close...
```

### Notes

`gTTS` requires an internet connection because the text-to-speech
conversion uses Google's service.

This utility is intended for converting text that you have the right or
permission to use. Generated audio should be handled in accordance with
the copyright, license, and terms that apply to the original text.

Privacy Note: gTTS uses Google's online text-to-speech functionality and requires an internet connection. 
Text submitted for conversion is sent to Google's servers for processing. 
Do not use this utility for confidential or sensitive information.

### Example Files

This repository may include:

``` text
Testing.txt
Testing.mp3
```

These demonstrate the expected input and output format.

---

## Version 3.0 – Neural Text-to-Speech and Universal Voice Selection

Following the initial release of Text-to-MP3, the utility was expanded to support more natural-sounding narration using neural text-to-speech technology.

Version 1.0 remains available for users who prefer the simpler Google Text-to-Speech (gTTS) implementation.

### Version History

**Version 1.0 – Initial Release (Google Text-to-Speech)**

- Implemented text-to-speech conversion using gTTS.
- Introduced Windows drag-and-drop functionality.
- Implemented automatic MP3 generation and audio duration calculation.

**Version 2.0 – Neural Text-to-Speech**

- Replaced gTTS with the Edge-TTS Python library.
- Initially implemented a hardcoded British female neural narrator (Sonia).
- Added configurable speech rate, pitch, and volume.
- Added network timeout parameters and exception handling.
- Retained the original drag-and-drop functionality.

**Version 3.0 – Universal Voice Selection**

- Replaced the hardcoded narrator with an interactive voice selection menu.
- Added eight male and female neural narrator options across four regional English accents.
- Implemented dictionary-based voice management, input validation, and default voice selection.
- Added voice-specific MP3 filenames to prevent recordings generated using different narrators from overwriting one another.
- Retained the original drag-and-drop workflow, timeout parameters, and exception handling.

### Available Narrator Voices

| Option | Narrator | Regional Accent | Voice |
|---|---|---|---|
| 1 | Sonia (Default) | British | Female |
| 2 | Ryan | British | Male |
| 3 | Jenny | American | Female |
| 4 | Guy | American | Male |
| 5 | Natasha | Australian | Female |
| 6 | William | Australian | Male |
| 7 | Emily | Irish | Female |
| 8 | Connor | Irish | Male |

### Version 3.0 Requirements

The script was developed for **Python 3.10**.

Install the required packages from PowerShell or Command Prompt:

```powershell
py -3.10 -m pip install edge-tts
py -3.10 -m pip install mutagen
```

No API key is required. An active internet connection is required.

### Using Version 3.0

1. Drag a `.txt` file onto `Convert_Text_to_Audio_3.0.py`.
2. Select a narrator from the interactive menu (or press Enter to use the default narrator).
3. Wait for the neural text-to-speech conversion to complete.
4. Retrieve the generated MP3 from the same directory as the original text file.

For example, selecting Emily, the Irish female narrator, generates:

```text
Testing.txt
      ↓
Drag onto Convert_Text_to_Audio_3.0.py
      ↓
Select Voice: 7 (Emily)
      ↓
Testing_en-IE-EmilyNeural.mp3
```

### Speech Configuration

Speech parameters can be modified directly in the Python script. The default settings are:

| Parameter | Default |
|---|---|
| Speech rate | `-5%` |
| Pitch | `+0Hz` |
| Volume | `+0%` |
| Connection timeout | 30 seconds |
| Receive timeout | 180 seconds |

### Example Audio

The following example files demonstrate the original and updated text-to-speech implementations:

- [`Testing.txt`](Testing.txt) – Original input text.
- [`Testing.mp3`](Testing.mp3) – Version 1.0 Google Text-to-Speech example.
- [`Testing_en-IE-EmilyNeural.mp3`](Testing_en-IE-EmilyNeural.mp3) – Version 3.0 Irish female neural narrator example.

### Voice Demonstrations – Compare All Eight Narrators

The [Voice_Tests](Voice_Tests/) directory contains a standardized law school-themed demonstration script and corresponding MP3 recordings generated using all eight neural narrator voices available in Version 3.0.

Each recording uses the same source text, allowing users to directly compare pronunciation, pacing, intonation, clarity, and regional accents before selecting their preferred narrator.

**Source Text:** [Testing_Law_School.txt](Voice_Tests/Testing_Law_School.txt)

| Regional Accent | Female Narrator | Male Narrator |
|---|---|---|
| British | [Sonia](Voice_Tests/Testing_Law_School_en-GB-SoniaNeural.mp3) | [Ryan](Voice_Tests/Testing_Law_School_en-GB-RyanNeural.mp3) |
| American | [Jenny](Voice_Tests/Testing_Law_School_en-US-JennyNeural.mp3) | [Guy](Voice_Tests/Testing_Law_School_en-US-GuyNeural.mp3) |
| Australian | [Natasha](Voice_Tests/Testing_Law_School_en-AU-NatashaNeural.mp3) | [William](Voice_Tests/Testing_Law_School_en-AU-WilliamNeural.mp3) |
| Irish | [Emily](Voice_Tests/Testing_Law_School_en-IE-EmilyNeural.mp3) | [Connor](Voice_Tests/Testing_Law_School_en-IE-ConnorNeural.mp3) |

Users can download and listen to these recordings without installing Python or running the conversion utility.

The directory also includes a copy of the Version 3.0 Python script for reproducing the demonstrations.

### Potential Applications

- Audiobook generation
- Educational materials
- Study guides and examination preparation
- Audio narration of personal notes
- Listening to existing text documents

### Third-Party Libraries and Service Information

Version 3.0 uses the open-source Edge-TTS Python library, which provides an unofficial interface to Microsoft's Edge online neural text-to-speech service.

- GitHub: https://github.com/rany2/edge-tts
- PyPI: https://pypi.org/project/edge-tts/
- Edge-TTS License: LGPL-3.0

Edge-TTS is not an officially supported Microsoft Azure Speech API. Service availability, supported voices, and usage requirements may change.

**Privacy Note:** Text submitted using Version 3.0 is transmitted to an external online service for speech processing. Do not use this utility to process confidential, proprietary, or sensitive information.

Users are responsible for complying with applicable copyright requirements, third-party licenses, and service terms.

---


## License

MIT License.
