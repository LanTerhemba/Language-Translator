translations = {
    "hello": {
        "Igbo": "Ndewo", "Hausa": "Sannu", "Edo": "Koyo",
        "Igala": "Agba", "Tiv": "M sugh u",
    },
    "thank you": {
        "Igbo": "Daalụ", "Hausa": "Na gode", "Edo": "Uru ese",
        "Igala": "Nago", "Tiv": "M sugh u",
    },
    "good morning": {
        "Igbo": "Ụtụtụ ọma", "Hausa": "Ina kwana", "Edo": "Uviẹ",
        "Igala": "Wọla odudu", "Tiv": "U nder ver",
    },
    "good night": {
        "Igbo": "Ka chi foo", "Hausa": "Barka da dare", "Edo": "Ighẹdẹ",
        "Igala": "Ch'odudu du", "Tiv": "Yav dido(Sleep well/ Saa kpe(Till tomorrow))",
    },
    "water": {
        "Igbo": "Mmiri", "Hausa": "Ruwa", "Edo": "Amen",
        "Igala": "Omi", "Tiv": "Mngerem",
    },
    "food": {
        "Igbo": "Nri", "Hausa": "Abinci", "Edo": "Emwin",
        "Igala": "Ujẹnwu", "Tiv": "Kwaghyan",
    },
    "house": {
        "Igbo": "Ụlọ", "Hausa": "Gida", "Edo": "Uwa",
        "Igala": "Unyi", "Tiv": "Ya",
    },
    "school": {
        "Igbo": "Ụlọ akwụkwọ", "Hausa": "Makaranta", "Edo": "Ekpen",
        "Igala": "Unyi ukọchẹ", "Tiv": "Ikyogh",
    },
    "book": {
        "Igbo": "Akwụkwọ", "Hausa": "Littafi", "Edo": "Eko",
        "Igala": "Ọtakida", "Tiv": "Takerada",
    },
    "friend": {
        "Igbo": "Enyi", "Hausa": "Aboki", "Edo": "Oten",
        "Igala": "Onuku", "Tiv": "Huror",
    },
    "mother": {
        "Igbo": "Nne", "Hausa": "Uwa", "Edo": "Iye",
        "Igala": "Iye", "Tiv": "Ngo",
    },
    "father": {
        "Igbo": "Nna", "Hausa": "Uba", "Edo": "Era",
        "Igala": "Atah", "Tiv": "Baba",
    },
    "child": {
        "Igbo": "Nwa", "Hausa": "Yaro", "Edo": "Oma",
        "Igala": "Ọma", "Tiv": "Wan",
    },
    "love": {
        "Igbo": "Ịhụnanya", "Hausa": "Ƙauna", "Edo": "A ya ri (I love you)",
        "Igala": "Na fẹdo wẹ (I love you)", "Tiv": "Dooshima",
    },
    "come": {
        "Igbo": "Bịa", "Hausa": "Zo", "Edo": "Gharrie",
        "Igala": "Wá", "Tiv": "Va",
    },
    "go": {
        "Igbo": "Gaa", "Hausa": "Je", "Edo": "Gha mie",
        "Igala": "Ló", "Tiv": "Za",
    },
    "sit": {
        "Igbo": "Nọdụ ala", "Hausa": "Zauna", "Edo": "Gbe",
        "Igala": "Gwane", "Tiv": "Tema nya",
    },
    "eat": {
        "Igbo": "Rie", "Hausa": "Ci", "Edo": "Re",
        "Igala": "É-jẹú", "Tiv": "Ya",
    },
    "drink": {
        "Igbo": "Ṅụọ", "Hausa": "Sha", "Edo": "Mu",
        "Igala": "É-mɔ", "Tiv": "Ma",
    },
    "welcome": {
        "Igbo": "Nnọọ", "Hausa": "Barka da zuwa", "Edo": "Obokhian",
        "Igala": "Ọlalẹ", "Tiv": "M sugh u za van",
    },
}

languages = ['Igbo', 'Hausa', 'Edo', 'Igala', 'Tiv']

def get_translation(word, language):
    word = word.strip().lower()

    if not word:
        return 'Enter a word.'

    if not language:
        return 'Pick a language.'

    for english_word, language_data in translations.items():
        if word == english_word:
            translation = language_data[language]
            return f'{language}: {translation}'

    return 'Word not available'

import tkinter as tobi
from tkinter import ttk


def translate_word():
    word = word_entry.get()
    language = language_box.get()
    result_label.config(text=get_translation(word, language))


window = tobi.Tk()
window.title('Nigerian language translator')
window.geometry('500x250')

language_label = tobi.Label(
    window,
    text='Select Language: '
)
language_label.pack()

language_box = ttk.Combobox(
    window,
    values=languages,
    state="readonly"
)
language_box.pack()

word_label = tobi.Label(
    window,
    text="Enter English Word: "
)
word_label.pack()

word_entry = tobi.Entry(
    window,
    width=35
)
word_entry.pack()

translate_button = tobi.Button(
    window,
    text='Translate word',
    command=translate_word
)
translate_button.pack()

result_label = tobi.Label(
    window,
)
result_label.pack()

window.mainloop()
