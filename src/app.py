"""
WebP to JPEG Converter - GUI (Tkinter)
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
from pathlib import Path

from converter import convert_all

ICON_PATH = Path(__file__).parent / "icon.ico"


# ── Helpers ──────────────────────────────────────────────────────────────────

def pick_folder(string_var: tk.StringVar, title: str) -> None:
    """Open a folder picker and update the given StringVar."""
    folder = filedialog.askdirectory(title=title)
    if folder:
        string_var.set(folder)


def update_progress(bar: ttk.Progressbar, label: tk.Label, current: int, total: int) -> None:
    """Update the progress bar and label from any thread."""
    percent = int((current / total) * 100)
    bar["value"] = percent
    label.config(text=f"{current} / {total} files")
    bar.update_idletasks()


# ── Conversion runner (threaded) ──────────────────────────────────────────────

def run_conversion(app: "App") -> None:
    """Run conversion in a background thread to keep UI responsive."""
    input_folder  = app.input_var.get().strip()
    output_folder = app.output_var.get().strip()
    quality       = app.quality_var.get()

    if not input_folder or not output_folder:
        messagebox.showwarning("Missing folders", "Please select both input and output folders.")
        return

    app.set_ui_state(running=True)
    app.progress_bar["value"] = 0
    app.progress_label.config(text="Starting…")

    def on_progress(current, total):
        update_progress(app.progress_bar, app.progress_label, current, total)

    results = convert_all(input_folder, output_folder, quality, on_progress)

    app.set_ui_state(running=False)
    app.show_results(results)


# ── Main App class ────────────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WebP → JPEG Converter")
        self.resizable(False, False)
        self.configure(padx=20, pady=20)

        if ICON_PATH.exists():
            self.iconbitmap(str(ICON_PATH))

        self.input_var   = tk.StringVar()
        self.output_var  = tk.StringVar()
        self.quality_var = tk.IntVar(value=90)

        self._build_folder_row("Input folder (WebP):",  self.input_var,  "Select Input Folder",  row=0)
        self._build_folder_row("Output folder (JPEG):", self.output_var, "Select Output Folder", row=1)
        self._build_quality_row(row=2)
        self._build_progress(row=3)
        self._build_convert_button(row=4)

    # ── UI builders ───────────────────────────────────────────────────────────

    def _build_folder_row(self, label_text: str, string_var: tk.StringVar, dialog_title: str, row: int) -> None:
        tk.Label(self, text=label_text, anchor="w").grid(row=row, column=0, sticky="w", pady=(0, 4))

        frame = tk.Frame(self)
        frame.grid(row=row, column=1, columnspan=2, sticky="ew", pady=(0, 4))

        tk.Entry(frame, textvariable=string_var, width=45).pack(side="left", fill="x", expand=True)
        tk.Button(
            frame, text="Browse…",
            command=lambda: pick_folder(string_var, dialog_title)
        ).pack(side="left", padx=(6, 0))

    def _build_quality_row(self, row: int) -> None:
        tk.Label(self, text="JPEG Quality:").grid(row=row, column=0, sticky="w", pady=(8, 4))

        frame = tk.Frame(self)
        frame.grid(row=row, column=1, columnspan=2, sticky="w", pady=(8, 4))

        scale = tk.Scale(frame, from_=50, to=100, orient="horizontal", variable=self.quality_var, length=200)
        scale.pack(side="left")
        tk.Label(frame, textvariable=self.quality_var).pack(side="left", padx=(6, 0))

    def _build_progress(self, row: int) -> None:
        self.progress_bar = ttk.Progressbar(self, length=400, mode="determinate")
        self.progress_bar.grid(row=row, column=0, columnspan=3, sticky="ew", pady=(12, 4))

        self.progress_label = tk.Label(self, text="")
        self.progress_label.grid(row=row + 1, column=0, columnspan=3)

    def _build_convert_button(self, row: int) -> None:
        self.convert_btn = tk.Button(
            self, text="Convert", width=20, bg="#0078d4", fg="white",
            command=self.start_conversion
        )
        self.convert_btn.grid(row=row + 1, column=0, columnspan=3, pady=(16, 0))

    # ── Actions ───────────────────────────────────────────────────────────────

    def start_conversion(self) -> None:
        thread = threading.Thread(target=run_conversion, args=(self,), daemon=True)
        thread.start()

    def set_ui_state(self, running: bool) -> None:
        state = "disabled" if running else "normal"
        self.convert_btn.config(state=state)

    def show_results(self, results: dict) -> None:
        converted = len(results["converted"])
        failed    = len(results["failed"])

        msg = f"✅ Converted: {converted} file(s)"
        if failed:
            msg += f"\n❌ Failed: {failed} file(s)"

        self.progress_label.config(text="Done!")
        messagebox.showinfo("Conversion complete", msg)


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = App()
    app.mainloop()
