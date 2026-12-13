import customtkinter as ctk

# Theme change
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class QRGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window name and size
        self.title("QR Generator")
        self.geometry("850x550")
        self.resizable(False, False)

        # Divide into 2 parts
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # 1. Left Panel (Controls)
        self.left_frame = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=15)
        self.left_frame.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="nsew")

        # 2. Right Panel (Preview)
        self.right_frame = ctk.CTkFrame(self, fg_color="#F4F6F9", corner_radius=15)
        self.right_frame.grid(row=0, column=1, padx=(10, 20), pady=20, sticky="nsew")


if __name__ == "__main__":
    app = QRGeneratorApp()
    app.mainloop()
