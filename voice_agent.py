import speech_recognition
import pyttsx3
import pyaudio
import project_agent
import time

recognizer = speech_recognition.Recognizer()

generate_response = project_agent.generate_response

def say_loud(response: str):
    rocky = pyttsx3.init()
    rocky.setProperty('rate', 175)
    voices = rocky.getProperty('voices')
    # rocky.setProperty('voice', voices[4].id)
    rocky.say(response)
    
    return rocky.runAndWait()

def recogize_speech(voice):
    try:
        with speech_recognition.Microphone() as mic:
            recognizer.adjust_for_ambient_noise(mic, duration=0.2)
            text = recognizer.recognize_google(voice)
    except:
        recognizer = speech_recognition.Recognizer()
        text = "What did you say?"
    return text

# count = 0
# while count <= 10:
#     try:
#         with speech_recognition.Microphone() as mic:
#             recognizer.adjust_for_ambient_noise(mic, duration=0.2)
#             audio = recognizer.listen(mic)
#             print("Hello")
#             text = recognizer.recognize_google(audio)
#
#             print(f"Question: {text}")
#             text = text.lower()
#             if "thank" in text:
#                 break
#
#             response = generate_response(text)
#             print(f"Answer: {response}")
#             say_loud(response)
#             time.sleep(1)
#             count += 1
#     except :
#         recognizer = speech_recognition.Recognizer()
#         continue