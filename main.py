import random
from googletrans import Translator
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr


print('''
Приветсвуем вас в программе обучения английскому языку!
Программа пишет вам слово и его нужно произнести на английский язык!

''')

words_by_level = {
    "1": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "2": ["банан", "школа", "друг", "окно", "жёлтый"],
    "3": ["технология", "университет", "информация", "произношение", "воображение"]
}


print('''
Выберите уровень:
1 - легкий
2 - средний
3 - сложный

''')

level = input()
points = 0

for i in range(5):
    word = random.choice(words_by_level[level])
    print(f'скажите это слово: {word}')

    recording = sd.rec(
    int(5 * 44100), # длительность записи в сэмплах
        samplerate=44100,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", 44100, recording)
    print("Запись завершена, теперь распознаём...") 

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        print("Ты сказал:", text)
    except sr.UnknownValueError:           # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

    translator = Translator()
    translated = translator.translate(text, dest='ru')
    word2 = translated.text

    if word.lower() == word2.lower():
        print('правильно!')
        points += 1
    else:
        print(f'ошибка, вы сказали: {text}')

print(points)