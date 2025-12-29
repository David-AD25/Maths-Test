# 🧮 Math Quiz 

A simple terminal math quiz game where users can practice **addition** and **multiplication** with up to **3 attempts** per question. The game loops until the user chooses to **quit**.

---

## ✅ Features
- Greets the user by name.
- Choice of **addition** or **multiplication** per round.
- Random numbers in the range **0–12**.
- Up to **3 attempts** per question.
- Loop continues until the user quits.


---

## ▶️ How to Run
1. Save the script as `quiz.py`.
2. Open a terminal in the folder containing the file.
3. Run:
```
python quiz.py
```

---

## 🕹️ How to play
1. Enter your name when prompted.
2. Choose an operation:
   - `multiplication` for multiplication questions.
   - `addition` for addition questions.
   - `q` to quit.
3. Enter your answer as a whole number.
4. You have **up to 3 attempts** per question.

---

## 🧾 Example Session
```
Please enter your name: David
Hello David, welcome to the Quiz game!

Choose an operation (multiplication/addition), or enter 'q' to quit: multiplication
First number: 7
Second number: 6
What is the product of both numbers? 40
INCORRECT! Try again.
What is the product of both numbers? 42
CORRECT! You got it in 2 attempt(s).

Choose an operation (multiplication/addition), or enter 'q' to quit: q
Thanks for playing! Goodbye.
```

---

##  Technical Overview
### Program Flow
- `game_loop()` starts the app and calls `greet_user()`.
- The program enters a loop:
  - `user_choice()` prompts for the operation.
  - Calls `multiplication()` or `addition()`.
  - `q` breaks the loop.

### Functions
- `greet_user()`: Greets the user.
- `generate_number()`: Returns a random integer (0–12).
- `user_choice()`: Validates menu input.
- `multiplication()` / `addition()`: Ask question, validate input, give feedback.
- `game_loop()`: Main loop.

### Input Handling
- Menu input normalized with `.lower()`.
- Numeric answers validated with `try/except ValueError`.


