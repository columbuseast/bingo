import tkinter as tk
import random

class BingoCallerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bingo Caller")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='#1e3a8a')
        
        self.available_numbers = list(range(1, 76))
        self.called_numbers = []
        self.current_number = None
        
        # Bind keys
        self.root.bind('<space>', lambda e: self.call_number())
        self.root.bind('<Escape>', lambda e: self.root.destroy())
        self.root.bind('r', lambda e: self.reset_game())
        self.root.bind('R', lambda e: self.reset_game())
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Main container
        main_frame = tk.Frame(self.root, bg='#1e3a8a')
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Title
        title = tk.Label(main_frame, text="BINGO CALLER", 
                        font=('Arial', 48, 'bold'), 
                        bg='#1e3a8a', fg='white')
        title.pack(pady=20)
        
        # Current number display
        self.number_frame = tk.Frame(main_frame, bg='white', 
                                     relief='raised', borderwidth=5)
        self.number_frame.pack(pady=30, padx=50, fill='both', expand=True)
        
        self.letter_label = tk.Label(self.number_frame, text="", 
                                     font=('Arial', 120, 'bold'), 
                                     bg='white', fg='#2563eb')
        self.letter_label.pack(pady=(40, 0))
        
        self.number_label = tk.Label(self.number_frame, text="Press SPACE", 
                                     font=('Arial', 180, 'bold'), 
                                     bg='white', fg='#1f2937')
        self.number_label.pack(pady=(0, 40))
        
        # Stats
        self.stats_label = tk.Label(main_frame, text="Numbers Called: 0 / 75", 
                                    font=('Arial', 24), 
                                    bg='#1e3a8a', fg='white')
        self.stats_label.pack(pady=10)
        
        # Instructions
        instructions = tk.Label(main_frame, 
                               text="SPACE: Call Number  |  R: Reset  |  ESC: Exit", 
                               font=('Arial', 18), 
                               bg='#1e3a8a', fg='#93c5fd')
        instructions.pack(pady=10)
        
        # Called numbers display
        self.called_frame = tk.Frame(main_frame, bg='#1e3a8a')
        self.called_frame.pack(pady=20, fill='both', expand=True)
        
        self.called_label = tk.Label(self.called_frame, text="", 
                                     font=('Arial', 16), 
                                     bg='#1e3a8a', fg='white',
                                     justify='left')
        self.called_label.pack()
        
    def get_letter(self, number):
        if number <= 15:
            return 'B'
        elif number <= 30:
            return 'I'
        elif number <= 45:
            return 'N'
        elif number <= 60:
            return 'G'
        else:
            return 'O'
    
    def call_number(self):
        if not self.available_numbers:
            self.number_label.config(text="COMPLETE!")
            self.letter_label.config(text="")
            return
        
        number = random.choice(self.available_numbers)
        self.available_numbers.remove(number)
        self.called_numbers.insert(0, number)
        
        letter = self.get_letter(number)
        
        self.letter_label.config(text=letter)
        self.number_label.config(text=str(number))
        
        # Update stats
        self.stats_label.config(text=f"Numbers Called: {len(self.called_numbers)} / 75")
        
        # Update called numbers display
        self.update_called_display()
    
    def update_called_display(self):
        if not self.called_numbers:
            self.called_label.config(text="")
            return
        
        text = "Called Numbers:\n\n"
        for letter in ['B', 'I', 'N', 'G', 'O']:
            nums = [n for n in self.called_numbers if self.get_letter(n) == letter]
            if nums:
                nums_sorted = sorted(nums)
                text += f"{letter}: {', '.join(map(str, nums_sorted))}\n"
        
        self.called_label.config(text=text)
    
    def reset_game(self):
        self.available_numbers = list(range(1, 76))
        self.called_numbers = []
        self.current_number = None
        
        self.letter_label.config(text="")
        self.number_label.config(text="Press SPACE")
        self.stats_label.config(text="Numbers Called: 0 / 75")
        self.called_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = BingoCallerApp(root)
    root.mainloop()