import tkinter as tk
from tkinter import messagebox


class Attack:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage


class Stack:
    def __init__(self):
        self.items = []

    def push(self, attack):
        self.items.append(attack)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def clear(self):
        self.items.clear()

    def get_items(self):
        return self.items


class Player:
    def __init__(self, name):
        self.name = name
        self.combo = Stack()

    def perform_attack(self, attack):
        self.combo.push(attack)

    def undo_attack(self):
        return self.combo.pop()

    def get_current_attack(self):
        return self.combo.peek()

    def clear_combo(self):
        self.combo.clear()


class GameInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Fighting Game - Combo System")
        self.root.geometry("600x500")

        self.player = Player("Goku")

        self.attacks = [
            Attack("Punch", 10),
            Attack("Kick", 15),
            Attack("Kamehameha", 50),
            Attack("Final Attack", 100)
        ]

        self.create_interface()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="FIGHTING GAME - COMBO SYSTEM",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        player_label = tk.Label(
            self.root,
            text=f"Player: {self.player.name}",
            font=("Arial", 14)
        )
        player_label.pack()

        attacks_label = tk.Label(
            self.root,
            text="Available Attacks",
            font=("Arial", 14, "bold")
        )
        attacks_label.pack(pady=15)

        attacks_frame = tk.Frame(self.root)
        attacks_frame.pack()

        for attack in self.attacks:
            button = tk.Button(
                attacks_frame,
                text=f"{attack.name}\nDamage: {attack.damage}",
                width=15,
                height=3,
                command=lambda a=attack: self.perform_attack(a)
            )
            button.pack(side=tk.LEFT, padx=5)

        combo_label = tk.Label(
            self.root,
            text="CURRENT COMBO",
            font=("Arial", 14, "bold")
        )
        combo_label.pack(pady=25)

        self.combo_display = tk.Listbox(
            self.root,
            width=50,
            height=7,
            font=("Arial", 12)
        )
        self.combo_display.pack()

        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(pady=20)

        undo_button = tk.Button(
            buttons_frame,
            text="Undo Last Attack",
            width=18,
            command=self.undo_attack
        )
        undo_button.pack(side=tk.LEFT, padx=5)

        current_button = tk.Button(
            buttons_frame,
            text="Current Attack",
            width=18,
            command=self.show_current_attack
        )
        current_button.pack(side=tk.LEFT, padx=5)

        clear_button = tk.Button(
            buttons_frame,
            text="Clear Combo",
            width=18,
            command=self.clear_combo
        )
        clear_button.pack(side=tk.LEFT, padx=5)

    def perform_attack(self, attack):
        self.player.perform_attack(attack)
        self.update_combo()

    def undo_attack(self):
        removed_attack = self.player.undo_attack()

        if removed_attack is None:
            messagebox.showwarning(
                "Empty Stack",
                "There are no attacks to undo."
            )
        else:
            messagebox.showinfo(
                "Attack Removed",
                f"Removed attack: {removed_attack.name}"
            )

        self.update_combo()

    def show_current_attack(self):
        current_attack = self.player.get_current_attack()

        if current_attack is None:
            messagebox.showinfo(
                "Current Attack",
                "There is no current attack."
            )
        else:
            messagebox.showinfo(
                "Current Attack",
                f"Current attack: {current_attack.name}\n"
                f"Damage: {current_attack.damage}"
            )

    def clear_combo(self):
        self.player.clear_combo()
        self.update_combo()

    def update_combo(self):
        self.combo_display.delete(0, tk.END)

        attacks = self.player.combo.get_items()

        for number, attack in enumerate(attacks, start=1):
            self.combo_display.insert(
                tk.END,
                f"{number}. {attack.name} - Damage: {attack.damage}"
            )


root = tk.Tk()
app = GameInterface(root)
root.mainloop()