from pyscript import document

import json
import random
with open("english_words.json", "r", encoding="utf-8") as file:
    data = json.load(file)

from pyscript import document

# انتخاب عنوان و نقش کلمه
word = document.querySelector("h1")
part_of_speech = document.querySelector(".naghsh")
translation = document.querySelector(".tarjome")
audio = document.querySelector("#audio")

m1_english = document.querySelector(".m1-english")
m1_persian = document.querySelector(".m1-persian")
m2_english = document.querySelector(".m2-english")
m2_persian = document.querySelector(".m2-persian")
m3_english = document.querySelector(".m3-english")
m3_persian = document.querySelector(".m3-persian")
describe = document.querySelector(".describe")

def click():
 a=random.choice(data)
 word.innerText=a['word']
 part_of_speech.innerText=a['part_of_speech']
 translation.innerText=a['meaning_fa']
 audio.setAttribute("src", a['pronunciation_url'])
 m1_english.innerText=a['example_1']
 m1_persian.innerText=a['example_1_fa']
 m2_english.innerText=a['example_2']
 m2_persian.innerText=a['example_2_fa']
 m3_english.innerText=a['example_3']
 m3_persian.innerText=a['example_3_fa']
 describe.innerText=a['description_fa']
click()
def click1(event):
   click()
   

 
