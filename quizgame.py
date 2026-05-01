import tkinter as tk
from tkinter import messagebox

# ✅ Quiz Questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["Venus", "Mercury", "Mars", "Earth"],
        "answer": "Mercury"
    },
    {
        "question": "What is 12 x 12?",
        "options": ["132", "144", "154", "164"],
        "answer": "144"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["Edison", "Newton", "Bell", "Tesla"],
        "answer": "Bell"
    },
    {
        "question": "What is the largest ocean?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["Python", "HTML", "Java", "C++"],
        "answer": "HTML"
    },
    {
        "question": "What is the speed of light?",
        "options": ["3x10^8 m/s", "3x10^6 m/s", "3x10^10 m/s", "3x10^5 m/s"],
        "answer": "3x10^8 m/s"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["Van Gogh", "Picasso", "Da Vinci", "Rembrandt"],
        "answer": "Da Vinci"
    },
    {
        "question": "What is the capital of Japan?",
        "options": ["Seoul", "Beijing", "Bangkok", "Tokyo"],
        "answer": "Tokyo"
    },
    {
        "question": "Which is the fastest animal?",
        "options": ["Lion", "Cheetah", "Horse", "Eagle"],
        "answer": "Cheetah"
    }
]

# ✅ Main Quiz App Class
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Quiz Game")
        self.root.geometry("650x500")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        # Variables
        self.current_question = 0
        self.score = 0
        self.selected_answer = tk.StringVar()
        self.total_questions = len(questions)

        # Build UI
        self.build_ui()
        self.load_question()

    def build_ui(self):

        # 🔷 Title Label
        self.title_label = tk.Label(
            self.root,
            text="🧠 Python Quiz Game",
            font=("Arial", 22, "bold"),
            bg="#1e1e2e",
            fg="#cba6f7"
        )
        self.title_label.pack(pady=15)

        # 🔷 Progress Label
        self.progress_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12),
            bg="#1e1e2e",
            fg="#a6e3a1"
        )
        self.progress_label.pack()

        # 🔷 Score Label
        self.score_label = tk.Label(
            self.root,
            text="Score: 0",
            font=("Arial", 12, "bold"),
            bg="#1e1e2e",
            fg="#f9e2af"
        )
        self.score_label.pack()

        # 🔷 Question Box
        self.question_frame = tk.Frame(
            self.root,
            bg="#313244",
            padx=20,
            pady=20
        )
        self.question_frame.pack(pady=15, padx=30, fill="x")

        self.question_label = tk.Label(
            self.question_frame,
            text="",
            font=("Arial", 14, "bold"),
            bg="#313244",
            fg="#cdd6f4",
            wraplength=550,
            justify="center"
        )
        self.question_label.pack()

        # 🔷 Options Frame
        self.options_frame = tk.Frame(self.root, bg="#1e1e2e")
        self.options_frame.pack(pady=10)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(
                self.options_frame,
                text="",
                variable=self.selected_answer,
                value="",
                font=("Arial", 12),
                bg="#1e1e2e",
                fg="#cdd6f4",
                selectcolor="#45475a",
                activebackground="#1e1e2e",
                activeforeground="#cba6f7",
                cursor="hand2"
            )
            btn.grid(row=i, column=0, sticky="w", padx=30, pady=5)
            self.option_buttons.append(btn)

        # 🔷 Feedback Label
        self.feedback_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12, "bold"),
            bg="#1e1e2e",
            fg="white"
        )
        self.feedback_label.pack(pady=5)

        # 🔷 Next Button
        self.next_button = tk.Button(
            self.root,
            text="Next ➡",
            font=("Arial", 13, "bold"),
            bg="#cba6f7",
            fg="#1e1e2e",
            padx=20,
            pady=8,
            cursor="hand2",
            relief="flat",
            command=self.check_answer
        )
        self.next_button.pack(pady=10)

    def load_question(self):
        # Clear previous state
        self.selected_answer.set(None)
        self.feedback_label.config(text="")

        # Get current question
        q = questions[self.current_question]

        # Update progress and score
        self.progress_label.config(
            text=f"Question {self.current_question + 1} of {self.total_questions}"
        )
        self.score_label.config(text=f"Score: {self.score}")

        # Update question text
        self.question_label.config(text=q["question"])

        # Update options
        for i, btn in enumerate(self.option_buttons):
            btn.config(
                text=q["options"][i],
                value=q["options"][i]
            )

        # Update button text for last question
        if self.current_question == self.total_questions - 1:
            self.next_button.config(text="Finish ✅")
        else:
            self.next_button.config(text="Next ➡")

    def check_answer(self):
        answer = self.selected_answer.get()

        # Check if answer is selected
        if answer == "" or answer == "None":
            messagebox.showwarning("⚠️ Warning", "Please select an answer!")
            return

        # Check if answer is correct
        correct = questions[self.current_question]["answer"]
        if answer == correct:
            self.score += 1
            self.feedback_label.config(text="✅ Correct!", fg="#a6e3a1")
        else:
            self.feedback_label.config(
                text=f"❌ Wrong! Correct answer: {correct}",
                fg="#f38ba8"
            )

        # Update score display
        self.score_label.config(text=f"Score: {self.score}")

        # Move to next question or show result
        self.current_question += 1
        if self.current_question < self.total_questions:
            self.root.after(1000, self.load_question)
        else:
            self.root.after(1500, self.show_result)

    def show_result(self):
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        # Show result screen
        percentage = (self.score / self.total_questions) * 100

        if percentage == 100:
            emoji = "🏆"
            message = "Perfect Score! Outstanding!"
            color = "#f9e2af"
        elif percentage >= 70:
            emoji = "🎉"
            message = "Great Job! Well Done!"
            color = "#a6e3a1"
        elif percentage >= 40:
            emoji = "👍"
            message = "Good Try! Keep Practicing!"
            color = "#89b4fa"
        else:
            emoji = "😢"
            message = "Better Luck Next Time!"
            color = "#f38ba8"

        tk.Label(
            self.root,
            text=emoji,
            font=("Arial", 60),
            bg="#1e1e2e"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text="Quiz Completed!",
            font=("Arial", 24, "bold"),
            bg="#1e1e2e",
            fg="#cba6f7"
        ).pack()

        tk.Label(
            self.root,
            text=message,
            font=("Arial", 16),
            bg="#1e1e2e",
            fg=color
        ).pack(pady=10)

        tk.Label(
            self.root,
            text=f"Your Score: {self.score} / {self.total_questions}",
            font=("Arial", 18, "bold"),
            bg="#1e1e2e",
            fg="#f9e2af"
        ).pack(pady=5)

        tk.Label(
            self.root,
            text=f"Percentage: {percentage:.1f}%",
            font=("Arial", 14),
            bg="#1e1e2e",
            fg="#cdd6f4"
        ).pack(pady=5)

        # Play Again Button
        tk.Button(
            self.root,
            text="🔄 Play Again",
            font=("Arial", 13, "bold"),
            bg="#a6e3a1",
            fg="#1e1e2e",
            padx=20,
            pady=8,
            cursor="hand2",
            relief="flat",
            command=self.restart
        ).pack(pady=15)

        # Quit Button
        tk.Button(
            self.root,
            text="❌ Quit",
            font=("Arial", 13, "bold"),
            bg="#f38ba8",
            fg="#1e1e2e",
            padx=20,
            pady=8,
            cursor="hand2",
            relief="flat",
            command=self.root.quit
        ).pack()

    def restart(self):
        self.current_question = 0
        self.score = 0
        for widget in self.root.winfo_children():
            widget.destroy()
        self.build_ui()
        self.load_question()

# ✅ Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
