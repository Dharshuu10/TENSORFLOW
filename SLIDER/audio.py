import requests,random
import re,tls_client
import speech_recognition as sr

number_mapping = {
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9"
}
url='https://dd.prod.captcha-delivery.com/audio/2026-02-11/en/8f579b85d01fdda827f9da61fb602b7c',

def download_audio(url):
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
        'Referer': '',
    }

    response = requests.get(
        url,
        headers=headers,
    )
    print(response.status_code)
    audio_file='captcha_audio.wav'
    open(audio_file,'wb').write(response.content)
    return audio_file

def convert_audio_to_text(audio_file):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio_data)
        text=text.split(' ')
        main_text=[]
        for x_e in text:
            if x_e.lower() in number_mapping:
                main_text.append(number_mapping[x_e.lower()])
            else:
                if x_e.isdigit():
                    main_text.append(x_e)
        main_text=''.join(main_text)
        print(main_text)
                
        return main_text
    except sr.UnknownValueError:
        print("Speech recognition could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results from Google Web Speech API; {e}")

