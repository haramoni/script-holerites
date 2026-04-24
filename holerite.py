import os
import fitz
import customtkinter as ctk

from tkinter import filedialog, messagebox
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PDFDemoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Gerador Holerite")
        self.geometry("760x620")
        self.minsize(760, 620)

        self.pdf_entrada = ""
        self.pdf_saida = ""

        self._build_ui()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        container = ctk.CTkFrame(self, corner_radius=18)
        container.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        container.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            container,
            text="Gerador de Holerite",
            font=ctk.CTkFont(size=26, weight="bold"),
        )
        title.grid(row=0, column=0, pady=(24, 8), padx=20)

        subtitle = ctk.CTkLabel(
            container,
            text="Selecione um PDF, escolha a data e gere uma cÃ³pia.",
            font=ctk.CTkFont(size=14),
            text_color="gray70",
        )
        subtitle.grid(row=1, column=0, pady=(0, 20), padx=20)

        file_frame = ctk.CTkFrame(container, corner_radius=14)
        file_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        file_frame.grid_columnconfigure(0, weight=1)

        file_label = ctk.CTkLabel(
            file_frame,
            text="Documento PDF",
            font=ctk.CTkFont(size=16, weight="bold"),
        )
        file_label.grid(row=0, column=0, sticky="w", padx=16, pady=(14, 6))

        self.file_path_var = ctk.StringVar(value="Nenhum arquivo selecionado")

        file_path_label = ctk.CTkLabel(
            file_frame,
            textvariable=self.file_path_var,
            wraplength=620,
            justify="left",
            text_color="gray75",
        )
        file_path_label.grid(row=1, column=0, sticky="w", padx=16, pady=(0, 12))

        select_button = ctk.CTkButton(
            file_frame,
            text="Selecionar PDF",
            command=self.selecionar_pdf,
            height=40,
            corner_radius=10,
        )
        select_button.grid(row=2, column=0, sticky="w", padx=16, pady=(0, 16))

        date_frame = ctk.CTkFrame(container, corner_radius=14)
        date_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=10)
        date_frame.grid_columnconfigure((0, 1, 2), weight=1)

        date_label = ctk.CTkLabel(
            date_frame,
            text="Data",
            font=ctk.CTkFont(size=16, weight="bold"),
        )
        date_label.grid(row=0, column=0, columnspan=3, sticky="w", padx=16, pady=(14, 10))

        self.day_entry = ctk.CTkEntry(date_frame, placeholder_text="DD", height=40)
        self.day_entry.grid(row=1, column=0, sticky="ew", padx=(16, 8), pady=(0, 16))

        self.month_entry = ctk.CTkEntry(date_frame, placeholder_text="MM", height=40)
        self.month_entry.grid(row=1, column=1, sticky="ew", padx=8, pady=(0, 16))

        self.year_entry = ctk.CTkEntry(date_frame, placeholder_text="AAAA", height=40)
        self.year_entry.grid(row=1, column=2, sticky="ew", padx=(8, 16), pady=(0, 16))

        hoje = datetime.now()
        self.day_entry.insert(0, hoje.strftime("%d"))
        self.month_entry.insert(0, hoje.strftime("%m"))
        self.year_entry.insert(0, hoje.strftime("%Y"))

        info_frame = ctk.CTkFrame(container, corner_radius=14)
        info_frame.grid(row=4, column=0, sticky="ew", padx=20, pady=10)

        info_label = ctk.CTkLabel(
            info_frame,
            text=("Este gerador coloca a data selecionada nos holerites."),
            wraplength=640,
            justify="left",
            text_color="gray75",
        )
        info_label.grid(row=0, column=0, sticky="w", padx=16, pady=16)

        self.generate_button = ctk.CTkButton(
            container,
            text="Gerar Holerites Datados",
            command=self.gerar_pdf,
            height=52,
            corner_radius=12,
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        self.generate_button.grid(row=5, column=0, sticky="ew", padx=20, pady=(18, 8))

        self.status_var = ctk.StringVar(value="")
        status_label = ctk.CTkLabel(
            container,
            textvariable=self.status_var,
            text_color="gray75",
        )
        status_label.grid(row=6, column=0, pady=(4, 18), padx=20)

    def gerar_nome_unico(self, caminho_base):
        if not os.path.exists(caminho_base):
            return caminho_base

        nome, ext = os.path.splitext(caminho_base)
        contador = 1

        while True:
            novo_nome = f"{nome} ({contador}){ext}"
            if not os.path.exists(novo_nome):
                return novo_nome
            contador += 1

    def selecionar_pdf(self):
        caminho = filedialog.askopenfilename(
            title="Selecione um PDF",
            filetypes=[("Arquivos PDF", "*.pdf")],
        )

        if not caminho:
            return

        self.pdf_entrada = caminho
        dia, mes, ano = self.obter_data()

        nome_base, ext = os.path.splitext(caminho)

        caminho_saida = f"{nome_base}_holerite_{mes}_{ano}{ext}"
        self.pdf_saida = self.gerar_nome_unico(caminho_saida)

        self.file_path_var.set(caminho)
        self.status_var.set("PDF selecionado.")

    def obter_data(self):
        dia = self.day_entry.get().strip()
        mes = self.month_entry.get().strip()
        ano = self.year_entry.get().strip()

        try:
            data_obj = datetime.strptime(f"{dia}/{mes}/{ano}", "%d/%m/%Y")
            return (
                data_obj.strftime("%d"),
                data_obj.strftime("%m"),
                data_obj.strftime("%Y"),
            )
        except ValueError:
            return None

    def inserir_textos_pagina(self, page, dia, mes, ano):
        page.insert_text(fitz.Point(540.63, 733.84), dia, fontsize=7, rotate=90)
        page.insert_text(fitz.Point(540.63, 715.84), mes, fontsize=7, rotate=90)
        page.insert_text(fitz.Point(540.63, 696.84), ano, fontsize=7, rotate=90)

        page.insert_text(fitz.Point(540.63, 331.84), dia, fontsize=7, rotate=90)
        page.insert_text(fitz.Point(540.63, 313.84), mes, fontsize=7, rotate=90)
        page.insert_text(fitz.Point(540.63, 295.84), ano, fontsize=7, rotate=90)

    def gerar_pdf(self):
        if not self.pdf_entrada:
            messagebox.showerror("Erro", "Selecione um arquivo PDF.")
            return

        data = self.obter_data()
        if not data:
            messagebox.showerror("Erro", "Digite uma data vÃ¡lida.")
            return

        dia, mes, ano = data

        try:
            self.generate_button.configure(state="disabled")
            self.status_var.set("Gerando PDF...")

            doc = fitz.open(self.pdf_entrada)

            for page in doc:
                self.inserir_textos_pagina(page, dia, mes, ano)

            doc.save(self.pdf_saida)
            doc.close()

            self.status_var.set("PDF gerado com sucesso.")
            messagebox.showinfo("ConcluÃ­do", f"Arquivo salvo em:\n{self.pdf_saida}")

        except Exception as e:
            self.status_var.set("Falha ao gerar PDF.")
            messagebox.showerror("Erro", f"Erro:\n{e}")

        finally:
            self.generate_button.configure(state="normal")


if __name__ == "__main__":
    app = PDFDemoApp()
    app.mainloop()
