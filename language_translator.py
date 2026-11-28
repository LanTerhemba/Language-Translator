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

LANGUAGES = ("Igbo", "Hausa", "Edo", "Igala", "Tiv")




from translations import LANGUAGES, translations


def welcome_message():
    print("\nLANGUAGE TRANSLATOR")
    print("Translate common English words to Nigerian languages.")
    print(f"Languages: {', '.join(LANGUAGES)}")
    print(f"Available entries: {len(translations)}")


def select_language():
    while True:
        print("\nChoose a language")

        for number, language in enumerate(LANGUAGES, start=1):
            print(f"  {number}) {language}")
        choice = input("\nLanguage number: ").strip()

        if choice in {str(n) for n in range(1, len(LANGUAGES) + 1)}:
            selected = LANGUAGES[int(choice) - 1]
            print(f"Selected: {selected}")
            return selected
        print("Please enter a number from 1 to 5.")


def display_words():
    print("\nAvailable English words and phrases")
    for number, word in enumerate(translations, start=1):
        print(f"  {number:>2}. {word.title()}")


def translate_word(language):
    word = input("\nEnglish word or phrase: ").strip().lower()
    if word not in translations:
        print("Not found. Choose an entry from the available list.")
        return
    print(f"\n{word.title()}  →  {translations[word][language]} ({language})")


def translate_all(language):
    print(f"\nAll translations in {language}")
    for word, values in translations.items():
        print(f"  {word.title():<16}={values[language]}")


from translator_helpers import (
    display_words,
    select_language,
    translate_all,
    translate_word,
    welcome_message,
)


def main_menu(language):
    actions = {
        "1": lambda: translate_word(language),
        "2": display_words,
        "3": lambda: translate_all(language),
    }
    while True:
        print(f"\nMain menu · {language}")
        print("  1. Translate a word or phrase")
        print("  2. View available English entries")
        print("  3. View all translations")
        print("  4. Change language")
        print("  5. Exit")
        choice = input("\nChoose an option: ").strip()
        if choice in actions:
            actions[choice]()
        elif choice == "4":
            language = select_language()
        elif choice == "5":
            print("\n__Translator system ended__")
            break
        else:
            print("Please choose an option from 1 to 5.")


def main():
    welcome_message()
    main_menu(select_language())


if __name__ == "__main__":
    main()



