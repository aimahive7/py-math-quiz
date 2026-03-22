import tkinter as tk
from tkinter import messagebox
import random

class MathQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Math Quiz")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        self.score = 0
        self.total_questions = 0
        self.num1 = 0
        self.num2 = 0
        self.operator = ""
        self.correct_answer = 0

        self.setup_ui()
        self.new_question()

    def setup_ui(self):
        self.score_label = tk.Label(self.root, text=f"Score: {self.score}", font=("Arial", 12))
        self.score_label.pack(pady=10)

        self.question_label = tk.Label(self.root, text="", font=("Arial", 24, "bold"))
        self.question_label.pack(pady=20)

        self.answer_entry = tk.Entry(self.root, font=("Arial", 18), justify='center')
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind('<Return>', lambda e: self.check_answer())

        self.check_button = tk.Button(self.root, text="Submit Answer", command=self.check_answer, 
                                     font=("Arial", 12), bg="#4CAF50", fg="white", width=15)
        self.check_button.pack(pady=20)

        self.answer_entry.focus_set()

    def new_question(self):
        operators = ['+', '-', '*']
        self.operator = random.choice(operators)
        
        if self.operator == '+':
            self.num1 = random.randint(1, 50)
            self.num2 = random.randint(1, 50)
            self.correct_answer = self.num1 + self.num2
        elif self.operator == '-':
            self.num1 = random.randint(1, 50)
            self.num2 = random.randint(1, self.num1)  # Ensure positive result
            self.correct_answer = self.num1 - self.num2
        elif self.operator == '*':
            self.num1 = random.randint(1, 12)
            self.num2 = random.randint(1, 12)
            self.correct_answer = self.num1 * self.num2

        self.question_label.config(text=f"{self.num1} {self.operator} {self.num2} = ?")
        self.answer_entry.delete(0, tk.END)

    def check_answer(self):
        user_input = self.answer_entry.get().strip()
        
        if not user_input:
            messagebox.showwarning("Empty Input", "Please enter an answer.")
            return

        try:
            user_answer = int(user_input)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            return

        self.total_questions += 1
        if user_answer == self.correct_answer:
            self.score += 1
            messagebox.showinfo("Correct!", f"Well done! {self.num1} {self.operator} {self.num2} = {self.correct_answer}")
        else:
            messagebox.showerror("Incorrect", f"Wrong! {self.num1} {self.operator} {self.num2} = {self.correct_answer}")

        self.score_label.config(text=f"Score: {self.score}/{self.total_questions}")
        self.new_question()

if __name__ == "__main__":
    root = tk.Tk()
    app = MathQuizApp(root)
    root.mainloop()
