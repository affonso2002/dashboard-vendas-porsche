"""Embute data/vendas_porsche.csv no index.html (entre os marcadores DADOS)."""
import csv, json, re, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
with open(raiz/"data/vendas_porsche.csv", encoding="utf-8") as f:
    linhas = [{**r, "ano": int(r["ano"]), "preco": float(r["preco"])} for r in csv.DictReader(f)]
html = (raiz/"index.html").read_text(encoding="utf-8")
bloco = "/*DADOS*/" + json.dumps(linhas, ensure_ascii=False) + "/*FIM*/"
html = re.sub(r"/\*DADOS\*/.*?/\*FIM\*/", lambda _: bloco, html, flags=re.S)
(raiz/"index.html").write_text(html, encoding="utf-8")
print(f"{len(linhas)} vendas embutidas no index.html")
