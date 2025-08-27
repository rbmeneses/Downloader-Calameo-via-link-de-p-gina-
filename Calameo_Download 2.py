import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import requests
import os
import tempfile
import sys
from PyPDF2 import PdfMerger
import cairosvg
from progressbar import progressbar, ProgressBar

HEADERS = {"User-Agent": "Mozilla/5.0"}

# ==========================================================
# FUNÇÃO: usa a URL completa de uma página e baixa o livro
# ==========================================================
def download_book(sample_url, total_pages, output_pdf):
    # Divide a URL: antes do ? e depois
    if "?" not in sample_url:
        raise ValueError("A URL precisa conter o parâmetro _token_")
    base, query = sample_url.split("?", 1)

    # base = https://ps.calameoassets.com/{key}/p21.svgz
    prefix = base.rsplit("/", 1)[0]  # https://ps.calameoassets.com/{key}
    token_query = "?" + query        # preserva o token original (com %2F)

    pdf_pages = []
    with tempfile.TemporaryDirectory() as tmpdir:
        for i in progressbar(range(1, total_pages + 1)):
            url = f"{prefix}/p{i}.svgz{token_query}"
            svg_path = os.path.join(tmpdir, f"page_{i}.svg")
            pdf_path = os.path.join(tmpdir, f"page_{i}.pdf")
            try:
                r = requests.get(url, headers=HEADERS, timeout=15)
                r.raise_for_status()
                with open(svg_path, "wb") as f:
                    f.write(r.content)
                cairosvg.svg2pdf(url=svg_path, write_to=pdf_path)
                pdf_pages.append(pdf_path)
            except Exception as e:
                print(f"⚠️ Falha na página {i}: {e}")

        if not pdf_pages:
            print("\n❌ Nenhuma página baixada.")
            return

        merger = PdfMerger()
        for pdf in pdf_pages:
            merger.append(pdf)
        merger.write(output_pdf)
        merger.close()
        print(f"\n✅ Sucesso! PDF salvo como '{output_pdf}'")

# ==========================================================
# INTERFACE TKINTER
# ==========================================================
class TextRedirector:
    def __init__(self, widget): self.widget = widget
    def write(self, s): 
        self.widget.insert(tk.END, s); self.widget.see(tk.END)
    def flush(self): pass

class CalameoDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Downloader Calaméo (via link de página)")
        self.root.geometry("700x550")

        frame = tk.Frame(root, padx=10, pady=10)
        frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(frame, text="Cole aqui a URL de UMA página (pXX.svgz?...):", font=("Helvetica", 12)).pack(anchor="w")
        self.url_entry = tk.Entry(frame, font=("Helvetica", 12))
        self.url_entry.pack(fill=tk.X, pady=5)

        tk.Label(frame, text="Número total de páginas:", font=("Helvetica", 12)).pack(anchor="w")
        self.pages_entry = tk.Entry(frame, font=("Helvetica", 12))
        self.pages_entry.pack(fill=tk.X, pady=5)

        self.download_button = tk.Button(frame, text="Baixar Livro", command=self.start_thread,
                                         font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white")
        self.download_button.pack(fill=tk.X, pady=10, ipady=5)

        tk.Label(frame, text="Log:", font=("Helvetica", 12)).pack(anchor="w")
        self.log_area = scrolledtext.ScrolledText(frame, wrap=tk.WORD,
                                                  font=("Courier New", 10), bg="#2b2b2b", fg="#f0f0f0")
        self.log_area.pack(fill=tk.BOTH, expand=True)

        sys.stdout = TextRedirector(self.log_area)
        print("=== Downloader Calaméo (cole o link de uma página SVGZ) ===\n")

    def start_thread(self):
        url = self.url_entry.get().strip()
        total = self.pages_entry.get().strip()
        if not url or not url.startswith("http"):
            messagebox.showerror("Erro", "Cole uma URL válida (pXX.svgz?_token_=...)")
            return
        if not total.isdigit():
            messagebox.showerror("Erro", "Digite o número total de páginas.")
            return

        self.download_button.config(state=tk.DISABLED, text="Baixando...")
        self.log_area.delete("1.0", tk.END)

        thread = threading.Thread(target=self.run, args=(url, int(total)))
        thread.daemon = True
        thread.start()

    def run(self, url, total_pages):
        try:
            download_book(url, total_pages, "Livro_Calameo.pdf")
        except Exception as e:
            print(f"\n❌ Erro: {e}")
        finally:
            self.root.after(0, lambda: self.download_button.config(state=tk.NORMAL, text="Baixar Livro"))

# ==========================================================
# MAIN
# ==========================================================
if __name__ == "__main__":
    ProgressBar.print = lambda self, *args, **kwargs: print(*args, file=sys.stdout, **kwargs)
    root = tk.Tk()
    app = CalameoDownloaderApp(root)
    root.mainloop()
