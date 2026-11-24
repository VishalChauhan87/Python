"""import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):

    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

if __name__ == "__main__":
    speak("Initializing Neo....")
    while True:
        r= sr.Recognizer()

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word= r.recognize_google(audio)
            if(word.lower()== "Neo"):
                speak("Ya")
                #Listen for command
                with sr.Microphone() as source:
                    print("Neo Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))"""



import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Neo:", text)
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    command = command.lower().strip()
    print("Command detected:", command)

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    else:
        speak("Sorry, I did not understand the command")


if __name__ == "__main__":
    speak("Initializing Neo")

    try:
        with sr.Microphone() as source:
            print("Adjusting microphone for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)

            speak("Neo is ready. Say Neo to activate me.")

            while True:
                try:
                    print("\nListening for Neo...")

                    audio = recognizer.listen(
                        source,
                        timeout=None,
                        phrase_time_limit=3
                    )

                    word = recognizer.recognize_google(
                        audio,
                        language="en-IN"
                    ).lower().strip()

                    print("Heard:", word)

                    # Activate when Neo is detected
                    if "neo" in word:
                        speak("Ya, bolo")

                        print("Neo active! Speak your command...")

                        audio = recognizer.listen(
                            source,
                            timeout=6,
                            phrase_time_limit=5
                        )

                        command = recognizer.recognize_google(
                            audio,
                            language="en-IN"
                        )

                        processCommand(command)

                except sr.WaitTimeoutError:
                    print("No speech detected. Listening again...")

                except sr.UnknownValueError:
                    print("Speech clear nahi thi. Dobara bolo.")

                except sr.RequestError as e:
                    print("Speech service error:", e)
                    speak("Speech service is unavailable")

    except Exception as e:
        print("Microphone or startup error:", e)


