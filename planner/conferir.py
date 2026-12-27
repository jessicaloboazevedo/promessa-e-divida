#!/usr/bin/env python3
"""Confere os CSVs do planner. Uso: python3 planner/conferir.py"""
import csv
from datetime import date
from pathlib import Path

AQUI = Path(__file__).parent
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
erros = []


def ler(nome):
    with open(AQUI / f"{nome}.csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def erro(texto):
    erros.append(texto)


fila, horas, parcelas = ler("Fila"), ler("Horas"), ler("Parcelas")
intocavel, conversas, furos, recibos = ler("Intocável"), ler("Conversas"), ler("Furos"), ler("Recibos")
promessas = {p["Promessa"]: p for p in fila}
horarios = {h["Horário"]: h for h in horas}

for nome, base in [("Parcelas", parcelas), ("Conversas", conversas), ("Recibos", recibos)]:
    for linha in base:
        if linha["Promessa"] not in promessas:
            erro(f"{nome}: a promessa '{linha['Promessa']}' não está na Fila")

ocupado = {}
for p in parcelas:
    prevista = float(p["Horas previstas"])
    if prevista > 2:
        erro(f"Parcela '{p['Parcela']}' passa de 2 horas")
    if not p["Data"]:
        continue
    h = horarios.get(p["Horário"])
    if h is None:
        erro(f"Parcela '{p['Parcela']}' está em um horário que não existe")
        continue
    if h["Origem"] not in ("Livre", "Troca"):
        erro(f"Parcela '{p['Parcela']}' usa hora que não vale ({h['Origem']})")
    if h["Fica vazia?"] == "Yes":
        erro(f"Parcela '{p['Parcela']}' ocupou a janela que devia ficar vazia")
    dia = DIAS[date.fromisoformat(p["Data"]).weekday()]
    if dia != h["Dia"]:
        erro(f"Parcela '{p['Parcela']}': {p['Data']} é {dia}, e o horário é de {h['Dia']}")
    if p["Data"] > promessas[p["Promessa"]]["Até quando"]:
        erro(f"Parcela '{p['Parcela']}' vence depois do prazo da promessa")
    chave = (p["Data"], p["Horário"])
    ocupado[chave] = ocupado.get(chave, 0) + prevista

for (dia, h), total in ocupado.items():
    if total > float(horarios[h]["Horas"]):
        erro(f"{dia}, {h}: {total} horas marcadas em uma janela de {horarios[h]['Horas']}")

for nome, p in promessas.items():
    soma = sum(float(x["Horas previstas"]) for x in parcelas if x["Promessa"] == nome)
    if soma != float(p["Horas combinadas"]):
        erro(f"'{nome}': as parcelas somam {soma} e o combinado é {p['Horas combinadas']}")
    quita = [r for r in recibos if r["Promessa"] == nome and r["Quita?"] == "Yes"]
    if p["Situação"] == "Quitada" and not quita:
        erro(f"'{nome}' está quitada e não tem recibo")
    if p["Situação"] == "Quitada" and any(x["Promessa"] == nome and x["Situação"] != "Feita" for x in parcelas):
        erro(f"'{nome}' está quitada com parcela em aberto")
    if p["Saída"] not in ("", "Inteira") and p["Para quem"] != "Eu" and not any(c["Promessa"] == nome for c in conversas):
        erro(f"'{nome}' mudou e não há recado em Conversas")

if not intocavel:
    erro("A base Intocável está vazia")
for f in furos:
    if not f["O que cai primeiro"]:
        erro(f"Furo '{f['O que pode furar']}' não diz o que cai primeiro")

print("\n".join(erros) if erros else
      f"Tudo certo: {len(fila)} promessas, {len(parcelas)} parcelas, {len(recibos)} recibos, nenhuma hora usada duas vezes.")
raise SystemExit(bool(erros))
