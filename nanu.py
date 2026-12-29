import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import urllib.request
import json

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "fd9f1a8402d84047afd979bdd698c2d6"


def speak(text):
    import pyttsx3
    voice = pyttsx3.init('sapi5')
    voice.say(text)
    voice.runAndWait()
    voice.stop()

from google import genai

client = genai.Client(api_key="AQ.Ab8RN6LDtC3l4nPDZBVf2iZcJCjUj6UPy3PngdAyxsgqhHiK9w")

def aiProcess(command):

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=command
    )

    return response.text
    
def presscommand(c):
    command = c.lower()

    if command == "open google":
        webbrowser.open("https://google.com")
    elif command == "open facebook":
        webbrowser.open("https://facebook.com")
    elif command == "open linkedin":
        webbrowser.open("https://linkedin.com")
    elif command == "open youtube":
        webbrowser.open("https://youtube.com")
    elif command.startswith("play"):
        try:
            song = command.split(" ", 1)[1].strip()
            webbrowser.open(musicLibrary.music[song])
        except (IndexError, KeyError):
            speak("Sorry, I could not find that song.")
    elif "news" in command:
        url = f"https://newsapi.org/v2/top-headlines?q=india&pageSize=5&apiKey={newsapi}"

        try:
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode("utf-8"))

            print("API RESPONSE:", data)
            print("STATUS:", data.get('status'))
            print("TOTAL NEWS:", data.get('totalResults'))

            articles = data.get('articles', [])
            if articles:
                speak("Here are today's top headlines")

                for article in articles[:5]:
                    title = article.get('title')

                    if title:
                        print(title)
                        speak(title)
            else:
                speak("Sorry, no news found.")

        except Exception as e:
            print("News Error:", e)
            speak("Sorry, I cannot fetch the news right now.")
    else:
        # Let OpenAI handle the request
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":
    speak("initializing NANU...")

    while True:
        print("Listening for NANU...")

        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio).lower()
            print("You said:", word)

            if(word.lower()=="nanu"):
                speak("Yes")
            
            with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    command_audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            command = recognizer.recognize_google(command_audio)
            print("Command:", command)
            presscommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            print("Could not understand audio")
        except Exception as e:
            print("Error:", e)


