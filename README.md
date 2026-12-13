<div align="center">

<img src="images/example.png" alt="QR Generator Sample Output" width="120" />

# QR Generator

**A modern, lightweight Python desktop application for creating styled, branded QR codes with custom module shapes, backgrounds, and center logos.**

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter 6.0+](https://img.shields.io/badge/CustomTkinter-6.0%2B-1F6AA5?style=for-the-badge)](https://github.com/TomSchimansky/CustomTkinter)
[![qrcode & Pillow](https://img.shields.io/badge/Imaging-qrcode%20%26%20Pillow-2E7D32?style=for-the-badge)](https://python-pillow.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-555555?style=for-the-badge)](#installation)

[Features](#features) •
[Example Output](#example-output) •
[Screenshots](#screenshots) •
[Installation](#installation) •
[Usage Guide](#usage-guide) •
[How It Works](#how-it-works) •
[Project Structure](#project-structure)

<br />

<img src="images/Screenshot%202.png" alt="QR Generator Application Interface" width="820" />

</div>

---

## Features

- **4 Custom QR Module Shapes** — Switch seamlessly between **Square**, **Smooth** (rounded modules & rounded finder eyes), **Dots** (circular dot matrix), and **Pixel** (gapped square grid).
- **Transparent & Custom-Colored Backgrounds** — Generate background-free RGBA transparent PNGs for clean overlays on posters, slides, or websites, or pick any custom RGB background color via the native color chooser.
- **Center Brand Logo Overlay** — Embed any `.png`, `.jpg`, or `.jpeg` logo right in the center of your QR code. Logos are automatically scaled to `22%` using high-quality Lanczos resampling and backed by **High Error Correction (`Level H`, ~30% recovery)** so codes remain reliably scannable.
- **Dual Export Formats (`PNG` & `JPG`)** — Export lossless PNGs (with full alpha transparency support) or compact RGB JPG files. Turning on transparency automatically locks export to `PNG` to prevent accidental alpha loss.
- **Instant Live Preview & Quick Actions** — Preview every tweak immediately in the `260×260` preview canvas inside a clean `850×550` two-panel light-mode interface, export via a native **Save As** dialog, or copy the encoded text/URL to your clipboard with one click.

---

## Example Output

Below is an actual QR code exported directly from **QR Generator**. Point your phone camera at it to test the live link!

<table>
  <tr>
    <td align="center" width="280">
      <img src="images/example.png" alt="Generated Example QR Code" width="220" />
      <br />
      <sub><em>Scan directly with any smartphone camera</em></sub>
    </td>
    <td>
      <table>
        <thead>
          <tr>
            <th>Setting</th>
            <th>Value Used</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Encoded Content</strong></td>
            <td><code>https://github.com/Nilupul925</code></td>
          </tr>
          <tr>
            <td><strong>QR Code Shape</strong></td>
            <td><code>Smooth</code> (Rounded modules &amp; rounded finder eyes)</td>
          </tr>
          <tr>
            <td><strong>Background</strong></td>
            <td><code>Transparent (No Background)</code></td>
          </tr>
          <tr>
            <td><strong>File Format</strong></td>
            <td><code>PNG</code> (RGBA with alpha transparency)</td>
          </tr>
          <tr>
            <td><strong>Center Logo</strong></td>
            <td>GitHub Mark (<code>22%</code> auto-scaled, alpha-preserved)</td>
          </tr>
          <tr>
            <td><strong>Error Correction</strong></td>
            <td><code>ERROR_CORRECT_H</code> (~30% damage/logo recovery)</td>
          </tr>
        </tbody>
      </table>
    </td>
  </tr>
</table>

---

## Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="images/Screenshot%201.png" alt="Clean Startup Interface" width="100%" />
      <br />
      <strong>1. Clean Startup Interface</strong><br />
      <sub>Minimalist two-panel workspace with controls on the left and a dedicated preview canvas on the right.</sub>
    </td>
    <td align="center" width="50%">
      <img src="images/Screenshot%206.png" alt="Custom Background Colors" width="100%" />
      <br />
      <strong>2. Custom Background Colors</strong><br />
      <sub>Pick any custom background color with the native color picker; the button updates live to indicate your chosen hue.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="images/Screenshot%202.png" alt="Smooth Style with Transparent PNG" width="100%" />
      <br />
      <strong>3. Smooth Style + Transparent PNG</strong><br />
      <sub>Rounded modules and rounded finder eyes with Transparent mode enabled (automatically locking export to PNG).</sub>
    </td>
    <td align="center" width="50%">
      <img src="images/Screenshot%203.png" alt="Dots Style QR Code" width="100%" />
      <br />
      <strong>4. Dots Style (<code>CircleModuleDrawer</code>)</strong><br />
      <sub>Modern circular dot-matrix modules paired with classic square finder eyes and a centered logo.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="images/Screenshot%204.png" alt="Pixel Style QR Code" width="100%" />
      <br />
      <strong>5. Pixel Style (<code>GappedSquareModuleDrawer</code>)</strong><br />
      <sub>Crisp gapped-square pixel aesthetic for a clean, modern geometric look.</sub>
    </td>
    <td align="center" width="50%">
      <img src="images/Screenshot%205.png" alt="Native Save As Export Dialog" width="100%" />
      <br />
      <strong>6. Native Export Dialog</strong><br />
      <sub>One-click Download opens your system Save As dialog pre-filtered to your selected <code>.png</code> or <code>.jpg</code> format.</sub>
    </td>
  </tr>
</table>

---

## Installation

### Prerequisites

- **Python 3.9 or higher** — Verify with `python --version` (or `python3 --version` on macOS/Linux).
- **Tkinter** — Included by default with official Python installers on **Windows** and **macOS**. On Ubuntu/Debian Linux, install it if missing:
  ```bash
  sudo apt-get update && sudo apt-get install python3-tk
  ```

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Nilupul925/qr-generator.git
   cd qr-generator
   ```

2. **Create and activate a virtual environment** *(recommended)*

   **Windows (PowerShell / Command Prompt):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application**
   ```bash
   python application.py
   ```

---

## Usage Guide

Follow these six steps to create and save a custom QR code:

1. **Enter Text or URL**
   Type or paste any website URL (for example, `https://github.com/Nilupul925`), plain text, contact string, or message into the **Enter Text or URL** field.

2. **Choose a QR Code Shape**
   Select one of the four module styles from the **QR Code Shape** segmented control:
   - **Square** — Traditional crisp square modules.
   - **Smooth** — Rounded data modules paired with rounded corner finder eyes.
   - **Dots** — Circular dot-matrix modules.
   - **Pixel** — Gapped square pixel grid.

3. **Configure Background Settings**
   - Toggle **Transparent (No Background)** **ON** to remove the background completely for transparent overlays, **or**
   - Leave transparency **OFF** and click **Pick Background Color** to choose a custom background color from your system color picker (the button updates to display your selected color).

   > [!NOTE]
   > When **Transparent (No Background)** is toggled ON, the **File Format** automatically switches to **PNG** and locks, and **Pick Background Color** is disabled — because the JPEG format does not support alpha transparency.

4. **Select File Format**
   Choose **PNG** (lossless quality and transparency support) or **JPG** (standard opaque JPEG image) under **File Format**.

5. **Add a Center Logo *(Optional)***
   Click **Add Center Logo (Optional)** and select any `.png`, `.jpg`, or `.jpeg` image file. Once loaded, the button updates to **`Logo Selected ✓`** and embeds your logo neatly in the center of the QR code at `22%` scale.

6. **Generate, Download, or Copy**
   - Click **Generate QR Code** to render your customized QR code in the right-hand preview panel.
   - Click **Download** to open the native **Save As** dialog and export your `.png` or `.jpg` file.
   - Click **Copy** to copy the encoded text or URL string directly to your system clipboard.

> [!TIP]
> **Best Practices for Reliable Scannability**
> - **Keep high contrast:** QR modules are rendered in black (`#000000`), so choose **white, pastel, or bright light background colors** (avoid dark backgrounds) to ensure fast recognition by all camera scanners.
> - **Use clean square/circular logos:** Logos with centered artwork and clear edges look sharpest when resized to the center overlay.

---

## How It Works

Every visual feature in `application.py` is powered by clean, modular Python code:

| Feature | Implementation in `application.py` |
| --- | --- |
| **Desktop UI Layout** | Fixed `850×550` light-mode `QRGeneratorApp(ctk.CTk)` window split into a left control panel and right preview panel. |
| **Module Geometry** | `qrcode.image.styledpil.StyledPilImage` paired with `SquareModuleDrawer`, `RoundedModuleDrawer`, `CircleModuleDrawer`, and `GappedSquareModuleDrawer`. In `Smooth` mode, `eye_drawer` also uses `RoundedModuleDrawer`. |
| **Logo Resilience** | Built with `qrcode.constants.ERROR_CORRECT_H` (~30% error recovery), allowing a centered `22%` logo overlay without breaking scans. |
| **Smart Transparency** | Converts background white pixels `(255, 255, 255)` to transparent RGBA `(255, 255, 255, 0)` **before** compositing the logo via `img.paste(logo, pos, mask=logo)` — keeping white details inside your logo completely opaque. |
| **Crisp Logo Scaling** | Resizes center logos using `PIL.Image.Resampling.LANCZOS` for sharp edges without pixelation. |
| **Clipboard & Saving** | Exports `PNG` (RGBA) or converts to `RGB` for `JPEG` via `tkinter.filedialog.asksaveasfilename`; copies input text/URL using `self.clipboard_append`. |

---

## Project Structure

```text
qr-generator/
├── application.py        # Main CustomTkinter GUI & QR generation logic
├── requirements.txt      # Python package dependencies
├── README.md             # Project documentation & visual showcase
├── .gitignore            # Git exclusions (.venv, workspace files)
└── images/               # Application screenshots and sample QR output
    ├── example.png       # Exported Smooth + Transparent + GitHub logo sample
    ├── Screenshot 1.png  # Startup workspace
    ├── Screenshot 2.png  # Smooth style + Transparent PNG + Logo
    ├── Screenshot 3.png  # Dots style + Logo
    ├── Screenshot 4.png  # Pixel style + Logo
    ├── Screenshot 5.png  # Native Save As export dialog
    └── Screenshot 6.png  # Custom background color picker preview
```

---

## Tech Stack

| Technology | Role |
| --- | --- |
| **Python 3.9+** | Core runtime language |
| **CustomTkinter** | Modern rounded-card desktop GUI components |
| **qrcode** | QR matrix generation, `ERROR_CORRECT_H`, and styled PIL module drawers |
| **Pillow (PIL)** | RGBA image compositing, custom color masks, Lanczos logo resizing, PNG/JPG export |
| **Tkinter** | Native OS dialogs (`colorchooser`, `filedialog`, `messagebox`) & clipboard API |

---

<div align="center">

Created by **Theekshana Nilupul** ([@Nilupul925](https://github.com/Nilupul925))

</div>
