# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
# Requires CustomTkinter:  pip install customtkinter
import customtkinter as ctk
import tkinter as tk


THEME_BG = "#2b2b2b"
THEME_FG = "#e8e8e8"
THEME_ACCENT = "#4a9eff"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#3c3c3c"
THEME_FONT_FAMILY = "Segoe UI"
THEME_FONT_SIZE = 10


def apply_theme(root):
    """Apply the project theme to a window. CustomTkinter styles per widget,
    so the widgets themselves carry the rest of the colours."""
    root.configure(fg_color=THEME_BG)


class Application:
    def __init__(self, root):
        self.root = root
        root.title("FBLA Coding and Programing")
        root.geometry("520x380")
        apply_theme(root)

        self.navigation_window = ctk.CTkFrame(root, border_width=2, fg_color=THEME_BG, width=130, height=380)
        self.navigation_window.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

        self.coordinator = ctk.CTkFrame(root, border_width=2, fg_color=THEME_BG, width=390, height=380)
        self.coordinator.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)

        self.volunteer = ctk.CTkFrame(root, border_width=2, fg_color=THEME_BG, width=390, height=380)
        self.volunteer.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)

        self.home = ctk.CTkFrame(root, border_width=2, fg_color=THEME_BG, width=390, height=380)
        self.home.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)

        self.w_introduction = ctk.CTkLabel(self.home, text="Welcome to [Name of whatever the program will be called] are you a volunteer or a coordinator?", wraplength=350, text_color=THEME_FG, font=ctk.CTkFont(family=THEME_FONT_FAMILY, size=THEME_FONT_SIZE), width=350, height=60)
        self.w_introduction.grid(row=0, column=0, columnspan=5, sticky="w", padx=4, pady=4)

        self.w_volunteer_button = ctk.CTkButton(self.home, text="I am a volunteer", command=self.on_w_volunteer_button, fg_color=THEME_ACCENT, text_color=THEME_ACCENT_FG, font=ctk.CTkFont(family=THEME_FONT_FAMILY, size=THEME_FONT_SIZE), width=96, height=32)
        self.w_volunteer_button.grid(row=1, column=1, sticky="w", padx=4, pady=4)

        self.w_coordinator_button = ctk.CTkButton(self.home, text="I am a coordinator", command=self.on_w_coordinator_button, fg_color=THEME_ACCENT, text_color=THEME_ACCENT_FG, font=ctk.CTkFont(family=THEME_FONT_FAMILY, size=THEME_FONT_SIZE), width=96, height=32)
        self.w_coordinator_button.grid(row=1, column=3, sticky="w", padx=4, pady=4)

        root.columnconfigure(0, minsize=138, weight=1)
        root.columnconfigure(1, minsize=398, weight=1)
        root.rowconfigure(0, minsize=388, weight=1)
        self.home.columnconfigure(0, minsize=18)
        self.home.columnconfigure(1, minsize=104)
        self.home.columnconfigure(2, minsize=132)
        self.home.columnconfigure(3, minsize=104)
        self.home.columnconfigure(4, minsize=32)
        self.home.rowconfigure(0, minsize=68)
        self.home.rowconfigure(1, minsize=40)

    def on_w_volunteer_button(self):
        pass

    def on_w_coordinator_button(self):
        pass


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    root = ctk.CTk()
    app = Application(root)
    root.mainloop()
