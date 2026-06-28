#A unica solucao que eu achei foi criando o arquivo validadores.py para realizar a validacao do CPF/CNPJ

import json
import pandas as pd

from datetime import datetime
from modelos import *
from validadores import validar_documento

# lista usada para registrar tudo o que foi corrigido
alertas = []

print("Lendo arquivo...")

df = pd.read_csv(
    "carteira.csv"
)

# remove cabecalho repetido encontrado dentro do arquivo
total_antes = len(df)

df = df[df["id"] != "id"]

if len(df) != total_antes:
    alertas.append(
        "Linha de cabeçalho duplicada removida"
    )

# remove registros completamente iguais
total_antes = len(df)

df = df.drop_duplicates()

if len(df) != total_antes:
    alertas.append(
        "Registros duplicados removidos"
    )

# substitui valores vazios por zero
# mantendo o registro na carteira
df["valor_nominal"] = (
    df["valor_nominal"]
    .fillna(0)
)

# garante que os valores sejam numericos
df["valor_nominal"] = (
    df["valor_nominal"]
    .astype(float)
)

# transforma de texto para data
df["data_aquisicao"] = pd.to_datetime(
    df["data_aquisicao"],
    dayfirst=True
)

df["data_vencimento"] = pd.to_datetime(
    df["data_vencimento"],
    dayfirst=True
)

direitos = []

# Nessa parte do código ocorre a validação de CPF/CNPJ, não foi possível realizar a verificação sem a criação
# de um documento arquivo adicional.

# documento permanece no sistema
# apenas recebe uma sinalização
for _, linha in df.iterrows():
    documento_invalido = (
        not validar_documento(
            linha["cpf_cnpj"]
        )
    )

    if documento_invalido:
        alertas.append(
            f"Documento inválido encontrado no ID {linha['id']}"
        )

    direito = DireitoCreditorio(
        id=linha["id"],
        cedente=linha["cedente"],
        cpf_cnpj=linha["cpf_cnpj"],
        sacado=linha["sacado"],
        valor_nominal=linha["valor_nominal"],
        data_aquisicao=linha["data_aquisicao"],
        data_vencimento=linha["data_vencimento"],
        status=linha["status"],
        numero_parcela=linha["numero_parcela"],
        documento_invalido=documento_invalido
    )

    direitos.append(
        direito
    )

carteira = Carteira(
    "Carteira FIDC",
    direitos
)

# estrutura que sera exportada para JSON
relatorio = {
    "data_geracao":
    datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    ),

    "nome_carteira":
    carteira.nome,

    "total_registros":
    len(carteira.direitos),

    "valor_total":
    carteira.valor_total(),

    "taxa_inadimplencia_pct":
    round(
        carteira.taxa_inadimplencia(),
        2
    ),

    "resumo_por_cedente":
    carteira.relatorio_por_cedente(),

    "alertas":
    alertas
}

# salva o relatorio gerado no disco
with open(
    "relatorio.json",
    "w",
    encoding="utf-8"
) as arquivo:
    json.dump(
        relatorio,
        arquivo,
        ensure_ascii=False,
        indent=4
    )

print("Relatório gerado com sucesso")







