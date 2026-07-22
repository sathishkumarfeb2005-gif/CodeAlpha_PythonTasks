# CodeAlpha Python Internship Tasks

This repository contains the Python projects completed as part of my **CodeAlpha Python Internship**.

## 👨‍💻 Author

**Sathish Kumar P**

## 🛠️ Technologies Used

* Python
* Built-in Python Modules
* File Handling
* Loops and Conditional Statements
* Functions
* Random Module
* OS and Shutil Modules

---

# 📌 Task 1: Basic Chatbot

## Description

A simple rule-based chatbot that responds to predefined user inputs such as greetings, questions, and goodbye messages.

## Supported Commands

| User Input        | Chatbot Response              |
| ----------------- | ----------------------------- |
| hello / hi        | Hi! How can I help you?       |
| how are you       | I'm fine, thanks!             |
| what is your name | I am a simple Python chatbot. |
| bye               | Goodbye! Have a nice day!     |

## Features

* Accepts user input.
* Converts input to lowercase.
* Provides predefined responses.
* Runs continuously until the user types `bye`.

## Python Concepts Used

* Functions
* `if-elif-else`
* `while` loop
* User input
* String methods

## How to Run

```bash
python chatbot.py
```

---

# 📌 Task 2: Hangman Game

## Description

A simple command-line Hangman game where the player tries to guess a randomly selected word one letter at a time.

## Available Words

* apple
* python
* banana
* laptop
* flower

## Features

* Randomly selects a secret word.
* Provides 6 attempts.
* Displays hidden letters using underscores.
* Tracks guessed letters.
* Validates user input.
* Shows win or game-over messages.

## Python Concepts Used

* `random` module
* Lists
* Loops
* Conditional statements
* String handling
* User input validation

## How to Run

```bash
python hangman.py
```

---

# 📌 Task 3: Stock Portfolio Tracker

## Description

A simple Python application that calculates the total investment based on selected stocks and their quantities.

## Available Stocks

* AAPL
* TSLA
* GOOGL
* MSFT
* AMZN

## Features

* Accepts stock symbols from the user.
* Allows users to enter the quantity of stocks.
* Calculates investment value.
* Calculates total investment.
* Saves the final result in `portfolio.txt`.

## Python Concepts Used

* Dictionaries
* Loops
* Conditional statements
* User input
* File handling
* Basic arithmetic operations

## How to Run

```bash
python Stock_portfolio_tracker.py
```

---

# 📌 Task 4: Automation – PNG File Organizer

## Description

This Python automation script scans a source folder and moves all `.png` image files into a separate destination folder.

## Features

* Automatically creates the destination folder if it does not exist.
* Scans files from the source folder.
* Identifies PNG image files.
* Moves PNG files to the destination folder.
* Displays the files that were moved.

## Python Concepts Used

* `os` module
* `shutil` module
* File and folder handling
* `for` loop
* Conditional statements

## How to Run

```bash
python automation.py
```

---

# 📂 Project Structure

```text
CodeAlpha-Python-Tasks/
│
├── automation.py
├── chatbot.py
├── hangman.py
├── Stock_portfolio_tracker.py
├── portfolio.txt
└── README.md
```

---

# 🎯 Learning Outcomes

Through these projects, I practiced:

* Python programming fundamentals
* Automation using Python
* File and folder management
* Functions and loops
* Conditional logic
* User input handling
* Random word selection
* File handling
* Basic problem-solving skills

---

# 🚀 Conclusion

These projects helped me strengthen my Python programming skills and gain practical experience by building simple real-world applications and automation scripts.
