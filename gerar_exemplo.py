"""Gera uma base de EXEMPLO com 100 vendas (substitua pela sua base sanitizada)."""
import csv, random
random.seed(42)
modelos = {"911 Carrera": 1100000, "911 Turbo S": 2100000, "718 Cayman": 650000,
           "718 Boxster": 680000, "Macan": 560000, "Cayenne": 900000,
           "Panamera": 1050000, "Taycan": 850000}
locais = [("São Paulo","SP"),("Campinas","SP"),("Rio de Janeiro","RJ"),("Belo Horizonte","MG"),
          ("Curitiba","PR"),("Porto Alegre","RS"),("Brasília","DF"),("Florianópolis","SC"),
          ("Goiânia","GO"),("Recife","PE")]
pagamentos = ["Financiamento","À vista","Consórcio","Leasing"]
with open("data/vendas_porsche.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id","modelo","cidade","estado","ano","preco","pagamento"])
    for i in range(1,101):
        m = random.choice(list(modelos)); c,e = random.choice(locais)
        w.writerow([i,m,c,e,random.choice([2021,2022,2023,2024,2025]),
                    round(modelos[m]*random.uniform(.88,1.15),-3),
                    random.choices(pagamentos,[45,25,15,15])[0]])
