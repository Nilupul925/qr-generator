from tkinter import colorchooser, filedialog, messagebox

import customtkinter as ctk
import qrcode
from PIL import Image, ImageColor
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import SolidFillColorMask
from qrcode.image.styles.moduledrawers import (
    CircleModuleDrawer,
    GappedSquareModuleDrawer,
    RoundedModuleDrawer,
    SquareModuleDrawer,
)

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

        # Set bg color
        self.bg_color = "#FFFFFF"

        # Left panel setup
        self.setup_left_panel()

        # Keep the generated QR image and logo temporarily.
        self.qr_image = None
        self.logo_path = None

        # Right panel setup
        self.setup_right_panel()

    def setup_left_panel(self):
        # URL / Text Input
        ctk.CTkLabel(
            self.left_frame, text="Enter Text or URL", font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))
        self.url_entry = ctk.CTkEntry(
            self.left_frame, placeholder_text="https://example.com", height=40
        )
        self.url_entry.pack(fill="x", padx=20, pady=(0, 15))

        # QR Shape Selector
        ctk.CTkLabel(
            self.left_frame, text="QR Code Shape", font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=20, pady=(5, 5))
        self.shape_var = ctk.StringVar(value="Square")
        self.shape_selector = ctk.CTkSegmentedButton(
            self.left_frame,
            values=["Square", "Smooth", "Dots", "Pixel"],
            variable=self.shape_var,
        )
        self.shape_selector.pack(fill="x", padx=20, pady=(0, 15))

        # Transparent Switch & Color Picker
        ctk.CTkLabel(
            self.left_frame, text="Background Settings", font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=20, pady=(5, 5))
        self.transparent_var = ctk.BooleanVar(value=False)
        self.transparent_switch = ctk.CTkSwitch(
            self.left_frame,
            text="Transparent (No Background)",
            variable=self.transparent_var,
            command=self.toggle_transparent,
        )
        self.transparent_switch.pack(anchor="w", padx=20, pady=(5, 10))

        self.color_btn = ctk.CTkButton(
            self.left_frame,
            text="Pick Background Color",
            fg_color="#E5E7EB",
            text_color="black",
            command=self.pick_color,
        )
        self.color_btn.pack(fill="x", padx=20, pady=(0, 15))

        # File Format Toggle (PNG / JPG)
        ctk.CTkLabel(
            self.left_frame, text="File Format", font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=20, pady=(5, 5))
        self.format_var = ctk.StringVar(value="PNG")
        self.format_selector = ctk.CTkSegmentedButton(
            self.left_frame, values=["PNG", "JPG"], variable=self.format_var
        )
        self.format_selector.pack(fill="x", padx=20, pady=(0, 20))

        # A new button to select the logo
        self.logo_btn = ctk.CTkButton(
            self.left_frame,
            text="Add Center Logo (Optional)",
            fg_color="#E5E7EB",
            text_color="black",
            command=self.pick_logo,
        )
        self.logo_btn.pack(fill="x", padx=20, pady=(0, 15))

        # Generate Button
        self.generate_btn = ctk.CTkButton(
            self.left_frame,
            text="Generate QR Code",
            height=45,
            font=("Arial", 15, "bold"),
            command=self.generate_qr,
        )
        self.generate_btn.pack(fill="x", padx=20, pady=10)

    def pick_color(self):
        color = colorchooser.askcolor(title="Choose Background Color")[1]
        if color:
            self.bg_color = color
            self.color_btn.configure(fg_color=color)

    def toggle_transparent(self):
        if self.transparent_var.get():
            self.color_btn.configure(state="disabled")
            self.format_var.set("PNG")
            self.format_selector.configure(state="disabled")
        else:
            self.color_btn.configure(state="normal")
            self.format_selector.configure(state="normal")

    def setup_right_panel(self):
        # QR Code Preview Box
        self.preview_label = ctk.CTkLabel(
            self.right_frame,
            text="Your QR Code\nwill appear here",
            width=280,
            height=280,
            fg_color="#FFFFFF",
            corner_radius=12,
            font=("Arial", 14),
        )
        self.preview_label.pack(pady=(40, 25))

        # A separate frame to place the Download and Copy buttons in a single row
        self.btn_frame = ctk.CTkFrame(self.right_frame, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=30, pady=60)

        self.download_btn = ctk.CTkButton(
            self.btn_frame,
            text="Download",
            width=130,
            height=40,
            fg_color="#FFFFFF",
            text_color="#1F2937",
            border_width=1,
            border_color="#D1D5DB",
            hover_color="#F3F4F6",
            state="disabled",
            command=self.download_qr,
        )
        self.download_btn.pack(side="left", expand=True, padx=(0, 8))

        self.copy_btn = ctk.CTkButton(
            self.btn_frame,
            text="Copy",
            width=130,
            height=40,
            fg_color="#FFFFFF",
            text_color="#1F2937",
            border_width=1,
            border_color="#D1D5DB",
            hover_color="#F3F4F6",
            state="disabled",
            command=self.copy_qr,
        )
        self.copy_btn.pack(side="right", expand=True, padx=(8, 0))

    def generate_qr(self):
        data = self.url_entry.get().strip()
        if not data:
            messagebox.showwarning("Warning", "Please enter text or a URL!")
            return

        # Selecting a drawer based on the shape chosen by the user
        shape = self.shape_var.get()
        drawers = {
            "Square": SquareModuleDrawer(),
            "Smooth": RoundedModuleDrawer(),
            "Dots": CircleModuleDrawer(),
            "Pixel": GappedSquareModuleDrawer(),
        }
        selected_drawer = drawers.get(shape, SquareModuleDrawer())
        eye_drawer = (
            RoundedModuleDrawer() if shape == "Smooth" else SquareModuleDrawer()
        )

        # Setting the background color (initially it's white)
        is_transparent = self.transparent_var.get()
        bg_rgb = (255, 255, 255) if is_transparent else ImageColor.getrgb(self.bg_color)

        # Creating a QR code with high error correction
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=3,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(
            image_factory=StyledPilImage,
            module_drawer=selected_drawer,
            eye_drawer=eye_drawer,
            color_mask=SolidFillColorMask(back_color=bg_rgb, front_color=(0, 0, 0)),
        ).convert("RGBA")

        # Removing white pixels to make them transparent
        if is_transparent:
            datas = img.getdata()
            new_data = [
                (255, 255, 255, 0) if item[:3] == (255, 255, 255) else item
                for item in datas
            ]
            img.putdata(new_data)

        # Select a logo and stick it in the center.
        if self.logo_path:
            logo = Image.open(self.logo_path).convert("RGBA")
            qr_w, qr_h = img.size
            logo_size = int(qr_w * 0.22)
            logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

            pos = ((qr_w - logo_size) // 2, (qr_h - logo_size) // 2)
            img.paste(logo, pos, mask=logo)

        # Updating the Preview and Enabling Buttons
        self.qr_image = img
        preview_img = ctk.CTkImage(light_image=img, size=(260, 260))
        self.preview_label.configure(image=preview_img, text="")
        self.download_btn.configure(state="normal")
        self.copy_btn.configure(state="normal")

    def download_qr(self):
        if not self.qr_image:
            return

        file_format = self.format_var.get().lower()  # png or jpg
        file_path = filedialog.asksaveasfilename(
            defaultextension=f".{file_format}",
            filetypes=[(f"{file_format.upper()} files", f"*.{file_format}")],
        )

        if file_path:
            if file_format == "jpg":
                self.qr_image.convert("RGB").save(file_path, "JPEG")
            else:
                self.qr_image.save(file_path, "PNG")
            messagebox.showinfo("Success", "The QR code was saved successfully!")

    def copy_qr(self):
        data = self.url_entry.get().strip()
        if data:
            self.clipboard_clear()
            self.clipboard_append(data)
            messagebox.showinfo(
                "Copied", "The text/URL has been copied to the clipboard!"
            )

    def pick_logo(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if path:
            self.logo_path = path
            self.logo_btn.configure(text="Logo Selected ✓")


if __name__ == "__main__":
    app = QRGeneratorApp()
    app.mainloop()
