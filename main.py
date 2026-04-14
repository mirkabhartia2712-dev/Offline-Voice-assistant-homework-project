import speech_recognition as sr
import pyttsx3
from datetime import datetime
import random

def speak(text, voice_gender="female"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    
    # Voice Customization (Enhancement 4)
    voices = engine.getProperty('voices')
    if voice_gender == "male":
        engine.setProperty('voice', voices[0].id)  
    else:
        engine.setProperty('voice', voices[1].id)  
    
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Speak now...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"🤠🪅✔️ You said: {command}")
            return command.lower()
        
        # Better Error Handling (Enhancement 5)
        except sr.UnknownValueError:
            print("🤠🪅❌ Could not understand audio. Please try again.")
            speak("Sorry, I didn't catch that. Please speak again.", current_voice)
        except sr.RequestError as e:
            print(f"🤠🪅❌ API Error: {e}")
            speak("There was an error connecting to the speech service. Please try again.", current_voice)
    return ""

# Five interesting facts for the "fact" command (Enhancement 3)
facts = [
    "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that was still edible.",
    "A day on Venus is longer than a year on Venus.",
    "Octopuses have three hearts and blue blood.",
    "Bananas are berries, but strawberries are not.",
    "The Eiffel Tower can be 15 cm taller during the summer due to thermal expansion."
]

current_voice = "female"  # Default voice (Enhancement 4)
user_name = ""            # Store user name (Enhancement 2)

def respond_to_command(command):
    global current_voice, user_name

    # Enhancement 2: Store name
    if "my name is" in command:
        user_name = command.split("my name is")[-1].strip().title()
        speak(f"Got it! I'll remember your name is {user_name}.", current_voice)

    elif "hello" in command:
        # Enhancement 2: Greet personally if name is known
        if user_name:
            speak(f"Hi {user_name}! How can I help you?", current_voice)
        else:
            speak("Heyy! How can I be of great and considerable service to you today?", current_voice)

    elif "your name" in command:
        speak("I am your Python voice assistant.", current_voice)

    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}", current_voice)

    # Enhancement 1: Date command
    elif "date" in command:
        today = datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}", current_voice)

    # Enhancement 3: Fact command
    elif "fact" in command:
        speak(random.choice(facts), current_voice)

    # Enhancement 4: Voice customization
    elif "use male voice" in command:
        current_voice = "male"
        speak("Switched to male voice.", current_voice)
    elif "use female voice" in command:
        current_voice = "female"
        speak("Switched to female voice.", current_voice)

    elif "exit" in command or "stop" in command:
        speak("Goodbye!", current_voice)
        return False

    else:
        speak("I'm not sure how to help with that", current_voice)

    return True

def main():
    speak("Voice assistant activated. Say something!", current_voice)
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    main()