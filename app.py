import streamlit as st
import speech_recognition as sr
import io
import project_agent
import voice_agent

st.title("AI Voice Assistant")

# Record from mic in browser
audio_value = st.audio_input("Record a voice message")

if audio_value is not None:
    audio_bytes = audio_value.read()
    recognizer = sr.Recognizer()

    # Use audio bytes as file
    with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
        audio_data = recognizer.record(source)

    # Transcribe
    try:
        text = recognizer.recognize_google(audio_data)
        response = project_agent.generate_response(text)
        st.subheader(f"Question: {text}")
        st.write(f"Response: {response}")

        if response:
            voice_agent.say_loud(response)

    except sr.UnknownValueError:
        st.warning("Could not understand audio")
    except sr.RequestError as e:
        st.error(f"Could not request results; {e}")
