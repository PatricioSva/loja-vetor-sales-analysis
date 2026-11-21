"""Gera um conjunto fictício e reprodutível de pedidos da Loja Vetor."""
from pathlib import Path
import csv
import random
from datetime import date, timedelta

BASE = Path(__file__).resolve().parent
DADOS = BASE / 'dados'
PRODUTOS = [
    ('Mouse sem fio', 'Periféricos', 79.90, 36.20),
    ('Teclado mecânico', 'Periféricos', 239.90, 116.00),
    ('Mousepad', 'Periféricos', 39.90, 14.50),
    ('Hub USB-C', 'Acessórios', 129.90, 58.20),
    ('Cabo USB-C', 'Acessórios', 29.90, 9.50),
    ('Suporte notebook', 'Acessórios', 89.90, 39.00),
    ('SSD 500 GB', 'Armazenamento', 279.90, 190.00),
    ('Pendrive 64 GB', 'Armazenamento', 59.90, 27.50),
    ('Headset', 'Áudio', 179.90, 88.00),
    ('Microfone USB', 'Áudio', 249.90, 142.00),
]
CANAIS = ['Loja física', 'Site', 'Marketplace']
CAMPOS = ['pedido', 'data', 'produto', 'categoria', 'canal', 'quantidade', 'preco_unitario', 'custo_unitario', 'status']
METAS = [('Periféricos', 10000.0), ('Acessórios', 9000.0), ('Armazenamento', 10000.0), ('Áudio', 8000.0)]


def gerar():
    DADOS.mkdir(exist_ok=True)
    rng = random.Random(20261121)
    rows = []
    start = date(2026, 9, 1)
    for dia in range(30):
        d = (start + timedelta(days=dia)).isoformat()
        for k in range(7):
            prod, categoria, preco, custo = rng.choice(PRODUTOS)
            # Todos os pedidos válidos têm exatamente um item de produto (quantidade >= 1).
            rows.append([f'V{dia*7+k+1:04d}', d, prod, categoria,
                         rng.choices(CANAIS, weights=[5, 3, 2])[0],
                         rng.choice([1,1,1,2,2,3]), f'{preco:.2f}', f'{custo:.2f}', 'Concluída'])
    # Ruídos intencionais para ensinar limpeza: duplicata, cancelamento, quantidade inválida e pedido vazio.
    rows.append(rows[9].copy())
    rows.append(['V9991', '2026-09-18', 'Mousepad', 'Periféricos', 'Site', 2, '39.90', '14.50', 'Cancelada'])
    rows.append(['V9992', '2026-09-20', 'Cabo USB-C', 'Acessórios', 'Loja física', 0, '29.90', '9.50', 'Concluída'])
    rows.append(['', '2026-09-21', 'Hub USB-C', 'Acessórios', 'Marketplace', 1, '129.90', '58.20', 'Concluída'])
    with (DADOS / 'vendas_brutas.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f);writer.writerow(CAMPOS);writer.writerows(rows)
    with (DADOS / 'metas.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f);writer.writerow(['categoria','meta_faturamento']);writer.writerows(METAS)
    return len(rows)

if __name__ == '__main__':
    print(f'{gerar()} linhas fictícias geradas, incluindo 4 registros para limpeza.')
