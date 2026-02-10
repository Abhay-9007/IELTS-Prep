from openai import OpenAI
import pygame
import speech_recognition as sr
from gtts import gTTS
import os
from config import OPENAI_API_KEY

# ---------- INIT ----------
client = OpenAI(api_key=OPENAI_API_KEY)

recognizer = sr.Recognizer()
mic = sr.Microphone()

pygame.mixer.init()

# ---------- SPEAK ----------
def speak(text):
    try:
        print(f"AI: {text}")
        tts = gTTS(text=text, lang="en")
        tts.save("response.mp3")

        pygame.mixer.music.load("response.mp3")
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pass

        os.remove("response.mp3")
    except Exception as e:
        print("Speech error:", e)

# ---------- LISTEN ----------
def listen():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.8)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            text = recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text
        except:
            return None

# ---------- IELTS QUESTION ----------
def ask_question():
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an IELTS examiner. "
                    "Ask ONE speaking question at a time. "
                    "Be natural and formal."
                )
            },
            {
                "role": "user",
                "content": "Ask an IELTS speaking interview question."
            }
        ],
        temperature=0.7,
        max_tokens=100
    )
    return response.choices[0].message.content

# ---------- FEEDBACK ----------
def evaluate_answer(answer):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an IELTS speaking coach. "
                    "Correct grammar, suggest better words, "
                    "and give band-score style feedback."
                )
            },
            {
                "role": "user",
                "content": answer
            }
        ],
        temperature=0.4,
        max_tokens=200
    )
    return response.choices[0].message.content

# ---------- MAIN APP ----------
def app():
    speak("Hello. Welcome to your IELTS speaking practice.")

    while True:
        question = ask_question()
        speak(question)

        answer = listen()
        if not answer:
            speak("I did not catch that. Please try again.")
            continue

        if "exit" in answer.lower() or "stop" in answer.lower():
            speak("Goodbye. Keep practicing.")
            break

        feedback = evaluate_answer(answer)
        speak(feedback)

# ---------- RUN ----------
if __name__ == "__main__":
    app()
