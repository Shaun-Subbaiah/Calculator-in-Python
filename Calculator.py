import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x480")
        self.root.resizable(False, False)
        self.root.configure(bg='#f0f0f0')
        
        self.expression = ""
        
        # Button colors
        self.colors = {
            'numbers': '#5C7A99',
            'operations': '#FF9F40',
            'equals': '#4CAF50',
            'clear': '#E57373'
        }
        
        # Screen
        self.display = tk.Entry(root, font=('Arial', 20), bd=10, 
                                insertwidth=2, width=14, justify='right',
                                bg='white', fg='#111111')
        self.display.grid(row=0, column=0, columnspan=4, pady=10, padx=10)
        
        # For keyboard input
        self.root.bind('<Key>', self.key_press)
        
        # Button info (text, color type)
        button_config = [
            ('7', 'numbers'), ('8', 'numbers'), ('9', 'numbers'), ('/', 'operations'),
            ('4', 'numbers'), ('5', 'numbers'), ('6', 'numbers'), ('*', 'operations'),
            ('1', 'numbers'), ('2', 'numbers'), ('3', 'numbers'), ('-', 'operations'),
            ('C', 'clear'), ('0', 'numbers'), ('.', 'numbers'), ('+', 'operations')
        ]
        
        # Creates the buttons
        row = 1
        col = 0
        for button_text, color_type in button_config:
            cmd = lambda x=button_text: self.click(x)
            tk.Button(root, text=button_text, width=5, height=2, 
                     font=('Arial', 14), command=cmd,
                     bg=self.colors[color_type], fg='white',
                     activebackground=self.colors[color_type],
                     relief='raised', bd=2).grid(row=row, column=col, 
                     padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        # Backspace
        tk.Button(root, text='←', width=11, height=2, 
                 font=('Arial', 14), command=self.backspace,
                 bg=self.colors['clear'], fg='white',
                 activebackground=self.colors['clear'],
                 relief='raised', bd=2).grid(row=row, column=0, 
                 columnspan=2, padx=5, pady=5, sticky='ew')

        # Equals
        tk.Button(root, text='=', width=11, height=2, 
                 font=('Arial', 14), command=lambda: self.click('='),
                 bg=self.colors['equals'], fg='white',
                 activebackground=self.colors['equals'],
                 relief='raised', bd=2).grid(row=row, column=2, 
                 columnspan=2, padx=5, pady=5, sticky='ew')
    
    def click(self, key):
        if key == '=':
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)
                self.expression = result
            except:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression = ""
        elif key == 'C':
            self.expression = ""
            self.display.delete(0, tk.END)
        else:
            self.expression += str(key)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)
    
    # Keyboard input
    def key_press(self, event):
        key = event.char
        # Numbers and smybols
        if key in '0123456789+-*/.':
            self.click(key)
        # Enter / =
        elif event.keysym == 'Return':
            self.click('=')
        # Backspace
        elif event.keysym == 'BackSpace':
            self.backspace()
        # Escape / Delete
        elif event.keysym in ['Escape', 'Delete']:
            self.click('C')

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()