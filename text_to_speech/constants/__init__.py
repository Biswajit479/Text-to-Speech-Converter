from datetime import datetime

# Constant for TTS project
APPLICATION_NAME = "text_to_speech"
ARTIFACT_DIR_KEY = 'artifact'
AUDIO_DIR = 'tts_audio'
TEXT_DIR = 'tts_text'

TEXT_FILE_NAME = "userInput.txt"

# creating a timestamp for the current time
fmt = "%y-%m-%d-%H-%M-%S"
CURRENT_TIME_STAMP = f'{datetime.now().strftime(fmt)}'