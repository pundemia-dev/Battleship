import customtkinter as ctk
import logging
from icecream import ic, install
from os.path import exists 

from core.battleship import Battleship

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

def warn(s):
    logging.info(s)
    print(s)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        if not exists("./app.log"):
            manual = Instructions()

        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
            filename='app.log',
            filemode='a' 
        )
        ic.configureOutput(outputFunction=warn)

        self.title("Морской бой")
        self.geometry(f"{603}x{910}")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.battleship = Battleship(master=self)
        self.battleship.grid(row=0, column=0, padx=0, pady=0, sticky="nsew")


class Instructions(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Морской бой: инструкция")
        self.label1 = ctk.CTkLabel(self, text="При размещении кораблей - <R> для вращения")
        self.label1.grid(row=0, column=0, padx=20, pady=10, sticky="nsew")
        self.label2 = ctk.CTkLabel(self, text="Во время игры можно помечать клетки - <MouseRight>")
        self.label2.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")


if __name__ == "__main__":
    install()
    app = App()
    app.mainloop()
