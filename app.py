# date = 10th FEB 2026

# the thing i will add.
'''
1. add Speaking to the code.
2. listen to the user.
2.5 ask quesrions from user.
3. process the input via chatgpt.
4. generate the responce accordingly.
5. show the conversations to the user.
6. make a log file.
7. make a  history of the conversations.

'''
import openai
import pygame
import speech_recognition as sr
from gtts import gTTS
from config import OPENAI_API_KEY
import os

recognizer = sr.Recognizer()
pygame.mixer.init()
openai.api_key = OPENAI_API_KEY
recog = sr.Recognizer()              
mic = sr.Microphone()                
pygame.mixer.init()

def speak(text):
    #print(f"AI: {text}")
    try:
        tts = gTTS(text=text, lang='en') #             use 'hi' for Hindi
        tts.save("response.mp3")
        pygame.mixer.music.load("response.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pass
        os.remove("response.mp3")
    except Exception as e:
        error = f"Speech synthesis error: {str(e)}"
        print(f"Error: {error}")
        speak("Sorry Error4")


def listen():
    with mic as source:
        recog.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recog.listen(source, timeout=3, phrase_time_limit=5)
            text = recog.recognize_google(audio)
            if text.strip():
                print(text)
                return text

        except sr.WaitTimeoutError:
            print("~",end="")
        except sr.UnknownValueError:
            print("~",end="")
        except sr.RequestError:
            print("~",end="")

def askQuestions():
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an teacher, helping and asking students questions, so your student clear Interview and get placed."},
                {"role": "user", "content": "Generate a HR round Question or a intervies level question, for a student as an Interview..."}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("Error in the chat Model")
        error = f"OpenAI error: {str(e)}"
        print(f"Error: {error}")
        speak("Sorry Error5")
        return "Sorry, I couldn't process that request."
    
    
def process(text):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a teacher helping student encouraging and improving his/her communication skills , also he is praring for intervies, you are very helpful and kind. help reflecting his mistakes."},
                {"role": "user", "content": text}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("Error in the chat Model")
        error = f"OpenAI error: {str(e)}"
        print(f"Error: {error}")
        speak("Sorry Error5")
        return "Sorry, I couldn't process that request."

def app():
    print("hello")
    
    while True:
        ques = askQuestions()
        speak(ques)
        text = listen()
        responce = process(text)
        speak(responce)

if __name__ == 'main':
    app.run(debug=True)
    