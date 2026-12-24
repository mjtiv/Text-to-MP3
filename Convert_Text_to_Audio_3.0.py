#!/usr/bin/env python3.10

# Required Packages
import edge_tts
import sys
from mutagen.mp3 import MP3

'''

Program Overview:
    Convert Text to Audio v3.0 is a lightweight Python utility
    designed to convert plain text (TXT) files into MP3 audio
    recordings using neural text-to-speech technology.

    The program provides a simple drag-and-drop interface with
    an interactive narrator selection menu featuring male and
    female voices across multiple regional English accents,
    including American, British, Australian, and Irish.

    The utility is designed for generating audiobooks, educational
    materials, study guides, lecture recordings, and other forms
    of spoken narration from existing text documents.

Key Features:
    - Drag-and-drop TXT file input.
    - Eight selectable neural narrator voices.
    - Four regional English accents.
    - Configurable speech rate, pitch, and volume.
    - Automatic MP3 generation with voice-specific filenames.
    - Automatic audio duration calculation.
    - Configurable network timeouts.
    - Exception handling and error reporting.
    - No API key required.

Usage:
    1. Install the required Python packages listed below.
    2. Drag and drop a TXT file onto the Python script.
    3. Select the desired narrator from the voice selection menu.
    4. Wait for the text-to-speech conversion to complete.
    5. Retrieve the generated MP3 file from the source directory.

Required Python Packages:
    py -3.10 -m pip install edge-tts
    py -3.10 -m pip install mutagen

Text-to-Speech Engine:
    Edge-TTS

Source Code and Documentation:
    https://github.com/rany2/edge-tts

Python Package (PyPI):
    https://pypi.org/project/edge-tts/

Edge-TTS License:
    GNU Lesser General Public License v3.0 (LGPL-3.0)

Service Information:
    Utilizes Microsoft's Edge online neural text-to-speech
    service through the open-source Edge-TTS Python library.

    Edge-TTS is an unofficial interface and is not an
    officially supported Microsoft Azure Speech API.

    No API key is required.
    An active internet connection is required.
    Service availability and supported voices may change.
'''

def select_voice():

    voices = {
        "1": ("Sonia - British Female", "en-GB-SoniaNeural"),
        "2": ("Ryan - British Male", "en-GB-RyanNeural"),
        "3": ("Jenny - American Female", "en-US-JennyNeural"),
        "4": ("Guy - American Male", "en-US-GuyNeural"),
        "5": ("Natasha - Australian Female", "en-AU-NatashaNeural"),
        "6": ("William - Australian Male", "en-AU-WilliamNeural"),
        "7": ("Emily - Irish Female", "en-IE-EmilyNeural"),
        "8": ("Connor - Irish Male", "en-IE-ConnorNeural")
    }

    print("\n=====================================")
    print("       SELECT NARRATOR VOICE")
    print("=====================================\n")

    for key, value in voices.items():
        print(f"{key}. {value[0]}")

    print("\n=====================================")

    while True:

        choice = input(
            "Select voice (1-8) [Default: 1]: "
        ).strip() or "1"

        if choice in voices:
            print("\nSelected Voice: " + voices[choice][0])
            return voices[choice][1]

        print("Invalid selection. Please try again.")

###################################################################################
################################# MAIN FUNCTION ###################################
###################################################################################

def main():

    ################################Parameters#############################

    # Just drag and drop file onto python script
    file = sys.argv[1]
    #file = "Testing.txt"

    #######################################################################

    print ("Starting Program")
    print ("\n")

    # If file not a TXT kills the program with a warning message
    if not file.lower().endswith(".txt"):
        sys.exit("Error: File must be a .txt file")

    # Get the file name by splitting on the right side
    split_file_name = file.rsplit(".", 1)
    base_file_name = split_file_name[0]

    # Select Narrator Voice
    selected_voice = select_voice()

    print ("Starting to Read File: " + file)
    # Read the text into file
    with open(file, "r", encoding="utf-8") as open_file:
        text = open_file.read()
    print ("Done Reading File!")
    print ("\n")

    # Convert Text to Speech Using Selected Narrator Voice
    print ("Initializing Text to Speech")
    tts = edge_tts.Communicate(
        text=text,
        voice=selected_voice,
        rate="-5%",
        pitch="+0Hz",
        volume="+0%",
        connect_timeout=30,
        receive_timeout=180
    )

    print ("Done Initializing Text to Speech")
    print ("\n")

    # Save as MP3
    print ("Converting Text to Speech and Saving to MP3")
    output_file_name = (
        base_file_name + "_" + selected_voice + ".mp3")
    tts.save_sync(output_file_name)
    print("Done Converting and Saving File: " + output_file_name)
    print ("\n")

    # Get the Audio Size of the Final MP3 for Reference
    audio = MP3(output_file_name)
    seconds = audio.info.length
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    print(f"MP3 Length: {minutes}:{seconds:02d}")
    print ("\n")
    

    # Keeps the Window Open Till User Closes
    input("Press Enter to close...")

if __name__ == "__main__":
 
    # Error Handling if Script Crashes Out
    try:
        main()
    except Exception as e:
        print("\nERROR OCCURRED")
        print("Error Type:", type(e).__name__)
        print("Error Message:", str(e))
        input("\nPress Enter to close...")



###################################################################################
################################# Version Control #################################
###################################################################################


# Version 1.0 - Initial Release (Google Text-to-Speech)
# - Implemented Google Text-to-Speech (gTTS).
# - Added drag-and-drop TXT file input.
# - Added TXT file extension validation.
# - Implemented automatic MP3 file generation.
# - Added MP3 duration calculation using Mutagen.
# - Implemented basic console status messages.

# Version 2.0 - Neural Text-to-Speech (Sonia)
# - Replaced Google Text-to-Speech with Microsoft Edge-TTS.
# - Implemented Sonia, a British female neural voice.
# - Added configurable speech rate, pitch, and volume.
# - Added connection and receive timeout parameters.
# - Implemented exception handling and error reporting.
# - Improved console status messages.
# - Retained existing drag-and-drop functionality.

# Version 3.0 - Universal Voice Selection
# - Implemented an interactive narrator selection menu.
# - Added multiple male and female neural voices.
# - Added British, American, Australian, and Irish accents.
# - Implemented dictionary-based voice management.
# - Added user input validation and default voice selection.
# - Removed the need for separate voice-specific scripts.
# - Retained existing timeout and exception handling.
# - Retained existing drag-and-drop functionality.
# - Added voice-specific MP3 filenames to prevent overwriting
#   recordings generated using different narrator voices.