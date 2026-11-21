"""Rotina reprodutível de limpeza, análise de vendas e preparação de dados para ML."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DADOS = BASE / 'dados'
SAIDA = BASE / 'saida'


def limpar_vendas(brutas: pd.DataFrame):
    """Retorna vendas válidas e contagens de exclusões por motivo (ordem de prioridade)."""
    df = brutas.copy()
    df['pedido'] = df['pedido'].fillna('').astype(str).str.strip()
    df['status'] = df['status'].fillna('').astype(str).str.strip()
    df['quantidade'] = pd.to_numeric(df['quantidade'], errors='coerce')
    for coluna in ('preco_unitario', 'custo_unitario'):
        df[coluna] = pd.to_numeric(df[coluna], errors='coerce')
    df['data'] = pd.to_datetime(df['data'], errors='coerce')
    motivos = {}
    criterios = [
        ('pedido_vazio', df['pedido'].eq('')),
        ('nao_concluida', df['status'].ne('Concluída')),
        ('valores_invalidos', df['quantidade'].le(0) | df['quantidade'].isna() |
         df['preco_unitario'].le(0) | df['preco_unitario'].isna() |
         df['custo_unitario'].lt(0) | df['custo_unitario'].isna() | df['data'].isna()),
    ]
    for nome, condicao in criterios:
        mask = condicao.loc[df.index]
        motivos[nome] = int(mask.sum())
        df = df.loc[~mask].copy()
    duplicado = df.duplicated(subset='pedido', keep='first')
    motivos['pedidos_duplicados'] = int(duplicado.sum())
    df = df.loc[~duplicado].copy()
    if df.empty:
        raise ValueError('Nenhuma venda válida após limpeza')
    df['faturamento'] = (df['quantidade'] * df['preco_unitario']).round(2)
    df['custo_total'] = (df['quantidade'] * df['custo_unitario']).round(2)
    df['lucro_bruto'] = (df['faturamento'] - df['custo_total']).round(2)
    return df.sort_values(['data','pedido']).reset_index(drop=True), motivos


def analisar(vendas: pd.DataFrame, metas: pd.DataFrame):
    resumo_canal = vendas.groupby('canal', as_index=False).agg(
        pedidos=('pedido', 'nunique'), unidades=('quantidade','sum'),
        faturamento=('faturamento','sum'), custo_total=('custo_total','sum'),
        lucro_bruto=('lucro_bruto','sum'))
    resumo_produtos = vendas.groupby(['categoria', 'produto'], as_index=False).agg(
        pedidos=('pedido','nunique'), unidades=('quantidade','sum'),
        faturamento=('faturamento','sum'), custo_total=('custo_total','sum'),
        lucro_bruto=('lucro_bruto','sum'))
    resumo_produtos['margem_bruta_pct'] = (
        resumo_produtos['lucro_bruto'] / resumo_produtos['faturamento'] * 100).round(2)
    resumo_produtos = resumo_produtos.sort_values(['unidades','faturamento'], ascending=False).reset_index(drop=True)
    resumo_produtos.insert(0,'posicao',range(1,len(resumo_produtos)+1))
    categorias = vendas.groupby('categoria',as_index=False).agg(
        unidades=('quantidade','sum'), faturamento=('faturamento','sum'), lucro_bruto=('lucro_bruto','sum'))
    metas = metas.copy()
    metas['meta_faturamento'] = pd.to_numeric(metas['meta_faturamento'], errors='raise')
    comparacao = metas.merge(categorias, on='categoria', how='left', validate='one_to_one')
    for col in ('unidades','faturamento','lucro_bruto'):
        comparacao[col] = comparacao[col].fillna(0)
    comparacao['diferenca_meta'] = (comparacao['faturamento']-comparacao['meta_faturamento']).round(2)
    comparacao['situacao'] = comparacao['diferenca_meta'].ge(0).map({True:'Atingida',False:'Abaixo'})
    diarios = vendas.groupby('data',as_index=False).agg(
        pedidos=('pedido','nunique'), unidades=('quantidade','sum'),
        faturamento=('faturamento','sum'), lucro_bruto=('lucro_bruto','sum'))
    diarios['dia_mes'] = diarios['data'].dt.day
    diarios['dia_semana'] = diarios['data'].dt.dayofweek
    return {'canais':resumo_canal, 'produtos':resumo_produtos,
            'metas':comparacao, 'diaria_ml':diarios}


def salvar_resultados(vendas: pd.DataFrame, relatorios: dict, motivos: dict, destino=SAIDA):
    destino.mkdir(exist_ok=True, parents=True)
    vendas.to_csv(destino / 'vendas_limpas.csv', index=False)
    for nome, df in relatorios.items():
        df.to_csv(destino / f'{nome}.csv', index=False)
    pd.DataFrame([{'motivo':k,'excluidos':v} for k,v in motivos.items()]).to_csv(destino/'auditoria_limpeza.csv',index=False)

    canais = relatorios['canais'].sort_values('faturamento',ascending=False)
    fig, ax = plt.subplots(figsize=(9,5))
    ax.bar(canais['canal'], canais['faturamento'])
    ax.set_ylabel('Faturamento (R$)')
    ax.set_title('Loja Vetor | Faturamento por canal · Set/2026 (simulado)')
    fig.tight_layout();fig.savefig(destino/'faturamento_canais.png',dpi=150);plt.close(fig)

    top = relatorios['produtos'].head(7).iloc[::-1]
    fig,ax=plt.subplots(figsize=(9,5))
    ax.barh(top['produto'],top['lucro_bruto'])
    ax.set_xlabel('Lucro bruto (R$)')
    ax.set_title('Loja Vetor | Top 7 por unidades, lucro bruto (simulado)')
    fig.tight_layout();fig.savefig(destino/'lucro_produtos.png',dpi=150);plt.close(fig)


def executar():
    brutas = pd.read_csv(DADOS/'vendas_brutas.csv',dtype={'pedido':'string'})
    metas = pd.read_csv(DADOS/'metas.csv')
    vendas, motivos = limpar_vendas(brutas)
    relatorios = analisar(vendas, metas)
    salvar_resultados(vendas, relatorios, motivos)
    print(f'Loja Vetor | dados sintéticos | brutos={len(brutas)} limpos={len(vendas)} descartados={sum(motivos.values())}')
    print(f'Faturamento: R$ {vendas.faturamento.sum():,.2f} | lucro bruto: R$ {vendas.lucro_bruto.sum():,.2f}')
    print(f'Unidades: {int(vendas.quantidade.sum())} | pedidos: {vendas.pedido.nunique()}')
    print('Relatórios CSV e gráficos disponíveis em saida/.')
    return vendas, relatorios, motivos

if __name__ == '__main__':
    executar()
