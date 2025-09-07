import speech_recognition as sr
import pyttsx3
import pyautogui
import subprocess
import os

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to user input via microphone"""
    with sr.Microphone() as source:
        print("Listening for command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

def ask_llama(question):
    """Use Ollama CLI to ask Llama 3.2 1B model"""
    try:
        result = subprocess.run(
            ['ollama', 'run', 'llama3.2:1b', question],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        speak("Error communicating with Llama.")
        print(e)
        return ""

def confirm_action():
    """Ask for confirmation before proceeding"""
    speak("Do you want me to proceed?")
    print("Confirm action? Say yes or no.")
    response = listen()
    return 'yes' in response or 'yeah' in response

def execute_command(command):
    """Map processed command into actions"""
    if 'open notepad' in command:
        if confirm_action():
            pyautogui.hotkey('win', 'r')
            pyautogui.write('notepad')
            pyautogui.press('enter')
            speak("Opening Notepad.")
    elif 'close notepad' in command:
        if confirm_action():
            pyautogui.hotkey('alt', 'f4')
            speak("Closing Notepad.")
    elif 'create folder' in command:
        if confirm_action():
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            folder_name = "NewFolder"
            os.makedirs(os.path.join(desktop, folder_name), exist_ok=True)
            speak(f"Folder {folder_name} created on Desktop.")
    elif 'open browser' in command:
        if confirm_action():
            pyautogui.hotkey('win', 'r')
            pyautogui.write('chrome')  # Change to 'firefox', 'edge', etc. as needed
            pyautogui.press('enter')
            speak("Opening browser.")
    else:
        speak("Command not recognized. Trying to interpret.")
        response = ask_llama(command)
        speak(response)
        print("Llama response:", response)

def main():
    speak("Assistant is ready.")
    while True:
        command = listen()
        if command == "":
            continue
        if 'exit' in command or 'quit' in command:
            speak("Goodbye!")
            break
        execute_command(command)

if __name__ == "__main__":
    main()
