import os
from datetime import datetime

import fitz


def gerar_nome_unico(caminho_base):
    if not os.path.exists(caminho_base):
        return caminho_base

    nome, ext = os.path.splitext(caminho_base)
    contador = 1

    while True:
        novo_nome = f"{nome} ({contador}){ext}"
        if not os.path.exists(novo_nome):
            return novo_nome
        contador += 1


def normalizar_data(dia, mes, ano):
    data_obj = datetime.strptime(f"{dia}/{mes}/{ano}", "%d/%m/%Y")
    return (
        data_obj.strftime("%d"),
        data_obj.strftime("%m"),
        data_obj.strftime("%Y"),
    )


def montar_caminho_saida(pdf_entrada, mes, ano, pdf_saida=None):
    if pdf_saida:
        return gerar_nome_unico(pdf_saida)

    nome_base, ext = os.path.splitext(pdf_entrada)
    caminho_base = f"{nome_base}_holerite_{mes}_{ano}{ext}"
    return gerar_nome_unico(caminho_base)


def inserir_textos_pagina(page, dia, mes, ano):
    page.insert_text(fitz.Point(540.63, 733.84), dia, fontsize=7, rotate=90)
    page.insert_text(fitz.Point(540.63, 715.84), mes, fontsize=7, rotate=90)
    page.insert_text(fitz.Point(540.63, 696.84), ano, fontsize=7, rotate=90)

    page.insert_text(fitz.Point(540.63, 331.84), dia, fontsize=7, rotate=90)
    page.insert_text(fitz.Point(540.63, 313.84), mes, fontsize=7, rotate=90)
    page.insert_text(fitz.Point(540.63, 295.84), ano, fontsize=7, rotate=90)


def gerar_holerite(pdf_entrada, dia, mes, ano, pdf_saida=None):
    if not pdf_entrada:
        raise ValueError("Informe o caminho do PDF de entrada.")

    if not os.path.exists(pdf_entrada):
        raise FileNotFoundError(f"PDF de entrada nao encontrado: {pdf_entrada}")

    dia, mes, ano = normalizar_data(dia, mes, ano)
    caminho_saida = montar_caminho_saida(pdf_entrada, mes, ano, pdf_saida)

    doc = fitz.open(pdf_entrada)

    try:
        for page in doc:
            inserir_textos_pagina(page, dia, mes, ano)

        doc.save(caminho_saida)
    finally:
        doc.close()

    return caminho_saida


if __name__ == "__main__":
    caminho_gerado = gerar_holerite(
        pdf_entrada="holerites_pagamento.pdf",
        dia="24",
        mes="04",
        ano="2026",
    )
    print(f"Arquivo gerado com sucesso: {caminho_gerado}")
