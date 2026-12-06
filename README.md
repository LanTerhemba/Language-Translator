# 🗣️ Nigerian Language Translator

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Status](https://img.shields.io/badge/Status-Learning%20Project-orange)

A simple desktop app that translates common **English words** into **Nigerian languages**. Pick a language, type a word, click a button, and done! 🎉

---

## 📖 Table of Contents
- [Features](#-features)
- [Languages](#-languages)
- [Project Structure](#-project-structure)
- [How to Run](#-how-to-run)
- [How to Use](#-how-to-use)
- [Example](#-example)
- [Team](#-team)
- [Future Ideas](#-future-ideas)

---

## ✨ Features
- Translate English words into 5 Nigerian languages
- Easy dropdown to pick a language
- Friendly messages when something is missing (empty word, no language, word not found)
- Code split into 3 parts so a team can work on it together

## 🌍 Languages
| Language | Example (hello) |
|----------|-----------------|
| Igbo     | Ndewo           |
| Hausa    | Sannu           |
| Edo      | Koyo            |
| Igala    | Agba            |
| Tiv      | M sugh u        |

## 📁 Project Structure
```
nigerian-translator/
│
├── data.py     # Part 1: words and translations
├── logic.py    # Part 2: looks up the translation
├── main.py     # Part 3: the window (run this file)
└── README.md   # You are here 👋
```

## 🚀 How to Run
1. Make sure **Python 3** is installed. Tkinter comes with it.
2. Clone this repo:
   ```bash
   git clone https://github.com/your-username/nigerian-translator.git
   ```
3. Go into the folder:
   ```bash
   cd nigerian-translator
   ```
4. Start the app:
   ```bash
   python main.py
   ```

## 🖱️ How to Use
1. Choose a language from the dropdown
2. Type an English word (for example `water`)
3. Click **Translate word**
4. See the translation appear below the button

## 💡 Example
```
Select Language: Hausa
Enter English Word: water

Result: Hausa: Ruwa
```

## 👥 Team
| Part | File | Person |
|------|------|--------|
| 1 | `data.py` | Your name here |
| 2 | `logic.py` | Your name here |
| 3 | `main.py` | Your name here |

## 🔮 Future Ideas
- [ ] Add Yoruba
- [ ] Add more words
- [ ] Make the lookup shorter using direct dictionary access
- [ ] Add a "Clear" button
- [ ] Add pronunciation notes

## 📝 Notes
> Some translations include extra explanations in brackets, like `(I love you)`.
> If you spot a mistake in any translation, please open an issue or fix it in `data.py`. 🙏

---

Made with ❤️ and a lot of learning.
