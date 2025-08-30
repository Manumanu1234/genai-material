import threading
import random
import speech_recognition as sr
from gtts import gTTS
import io
import pygame
import time
import os
import subprocess
import datetime
import pyautogui
import pywhatkit as kit
from langchain.llms import Cohere
from constant import open_ai
cohere_api_key = "EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1"
llm = Cohere(cohere_api_key=cohere_api_key, temperature=0.8)
current_time = datetime.datetime.now()  
pygame.mixer.init()
Screenshot = pyautogui.screenshot()

is_listening = True
T_Mode = False
c_drive = "C:/"
d_drive = "D:/"


# Response Messages
greetings = [
    "Hello, sir. How may I assist you today?",
    "Good day, sir. What can I do for you?",
    "Greetings, sir. How can I be of service?",
    "Good to see you, sir. What would you like to know?",
    "Hello, sir. Do you need any assistance?",
    "Hi there, sir. How can I make your day better?",
    "Hello, sir. What can I help you with today?",
    "Good day, sir. How can I be of assistance?",
    "Greetings, sir. Do you need any help?",
    "Hello, sir. How may I be of service today?"
]



def recognize_speech():
    if not T_Mode:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                text = recognizer.recognize_google(audio)
                print(f"You said: {text}")
                return text.lower()
            except sr.UnknownValueError:
                print("Could not understand audio")
                return ""
            except sr.RequestError:
                print("Error with the Google Speech Recognition service")
                return ""
            except Exception as e:
                print(f"Listening error: {e}")
                return ""
    else:
        text = input("speak : ")
        return text

def speak(text):
    def run_speak():
        tts = gTTS(text=text, lang='en', slow=False)
        audio_data = io.BytesIO()
        tts.write_to_fp(audio_data)
        audio_data.seek(0)

        pygame.mixer.music.load(audio_data)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        print(text)
        
    threading.Thread(target=run_speak).start()

def greet():
    speak(random.choice(greetings))

# opening Softwares
def start(cmd):
    if 'brave' in cmd or 'browser' in cmd:
        speak("Opening Brave for you, sir")
        threading.Thread(target=lambda: os.system('""C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"')).start()

    if 'whatsapp' in cmd or 'chat' in cmd:
        speak("Opening WhatsApp for you, sir")
        threading.Thread(target=lambda: os.system('"C:\\Path\\To\\WhatsApp.exe"')).start()

    if 'spotify' in cmd:
        speak("Opening Spotify for you, sir")
        threading.Thread(target=lambda: os.system('"D:\\Software\\Spotify\\Spotify.exe"')).start()

# Killing softwares
def stop(cmd):
    if 'brave' in cmd or 'browser' in cmd:
        subprocess.call(["taskkill", "/F", "/IM", "brave.exe"])
        speak("Closing Brave for you, sir")

    if 'spotify' in cmd:
        subprocess.call(["taskkill", "/F", "/IM", "spotify.exe"])
        speak("Closing Spotify for you, sir")

#Screenshot function
def screenshot(): 
    speak("what should i name it sir")
    name = recognize_speech()
    speak("you want me to name it " + name)
    response = recognize_speech()
    Screenshot.save('C:\\Users\\asus\\OneDrive\\Pictures\\Assistant Screenshot\\'+str(name)+'.png')


#Serching algorithm
def search(data):
    myString = data
    newString = myString.replace('search', '')
    datas = llm(newString)
    speak("Your search results for"+datas)

def f_navigation():
    f_process = False
    speak('which file you want to open ')
    rp = recognize_speech()
    if 'd' in rp:
        while f_process == True:
            speak('What do you want me to do next')
            rp = recognize_speech()
            i = 1
            if 'list' in rp or 'ls' in rp:
                for item in os.listdir:
                    print(f"{i+1}. {item}")
            
            elif 'goto' in rp or 'open' in rp:
                if 'goto' in rp:
                    rp = rp.replace('goto ','')
                else:
                    rp = rp.replace('open ','')
                
                if os.path.exists(d_drive + '\\' + rp):
                    speak("path found")
                    d_drive = d_drive + '\\' + rp
                else:
                    speak("Path not found")




            elif 'leave' in rp or 'exit' in rp:
                exit

def listen_thread():
    global is_listening
    while True:
        if is_listening:
            cmd = recognize_speech()
            if 'start' in cmd and 'listening' in cmd or 'buddy' in cmd and 'wake' in cmd:
                is_listening = True
                greet()
            elif 'stop' in cmd and 'listening' in cmd:
                is_listening = False
            if is_listening:
                if 'switch' in cmd or 'enable' in cmd and 'text' in cmd:
                    T_Mode = True
                elif 'switch' in cmd or 'enable' in cmd and 'voice' in cmd:
                    T_Mode = False
                elif 'open' in cmd or 'start' in cmd:
                    start(cmd)
                elif 'close' in cmd or 'stop' in cmd:
                    stop(cmd)
                elif "what" in cmd and "time" in cmd:
                    if current_time.hour > 12:
                        print(str((current_time.minute))  + " Minute past " +str(abs(current_time.hour - 12)) + " PM")
                        speak(str((current_time.minute))  + " Minute past " +str(abs((current_time.hour - 12)) + " PM"))
                    else:
                        print(str((current_time.minute))  + " Minute past " +str(abs(current_time.hour - 12)) + " AM")
                        speak(str((current_time.minute))  + " Minute past " +str(abs(current_time.hour - 12)) + " AM")
                elif "screenshot" in cmd or "clip" in cmd:
                    screenshot()

                elif "search" in cmd or "what is " in cmd or "how" in cmd:
                    search(cmd)
                elif "navigate" in cmd or "folder" in cmd:
                    f_navigation()




greet()
threading.Thread(target=listen_thread, daemon=True).start()

# Keep the main thread alive
while True:
    time.sleep(1)