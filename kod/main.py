import tkinter as tk
from veritabani import VeriTabani
from arayuz import PetShopArayuz


def main():
    root = tk.Tk()
    db = VeriTabani("petshop.db")
    PetShopArayuz(root, db)
    root.mainloop()


if __name__ == "__main__":
    main()