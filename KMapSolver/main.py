import customtkinter as ctk

from modules.kmap_gui import KMapGUI


def main():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()

    root.title(
        "K-Map Solver"
    )

    root.geometry(
        "1000x850"
    )

    root.minsize(
        850,
        700
    )

    KMapGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()