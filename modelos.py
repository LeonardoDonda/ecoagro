from datetime import datetime

# data definida igual ao documento
DATA_REFERENCIA = datetime(2026,1,1)

class DireitoCreditorio:
    def __init__(
        self,
        id,
        cedente,
        cpf_cnpj,
        sacado,
        valor_nominal,
        data_aquisicao,
        data_vencimento,
        status,
        numero_parcela,
        documento_invalido=False
    ):

        # informacoes basicas do titulo

        self.id = id
        self.cedente = cedente
        self.cpf_cnpj = cpf_cnpj
        self.sacado = sacado
        self.valor_nominal = valor_nominal
        self.data_aquisicao = data_aquisicao
        self.data_vencimento = data_vencimento
        self.status = status
        self.numero_parcela = numero_parcela

        # criado durante a validacao
        self.documento_invalido = documento_invalido


    def esta_vencido(self):

        # verifica se a data de vencimento ja passou
        return self.data_vencimento < DATA_REFERENCIA


    def dias_em_atraso(self):

        # se ainda nao venceu, nao existe atraso
        if not self.esta_vencido():
            return 0

        return (
            DATA_REFERENCIA - self.data_vencimento
        ).days


    def inconsistencias(self):
        lista_erros = []

        # valores negativos ou zero nao fazem sentido
        if self.valor_nominal <= 0:
            lista_erros.append(
                "Valor nominal inválido"
            )

        # aquisicao apos vencimento gera conflito logico
        if self.data_aquisicao > self.data_vencimento:
            lista_erros.append(
                "Data aquisição maior que vencimento"
            )

        # regra criada para detectar possiveis erros
        if (
            self.status == "liquidado"
            and self.esta_vencido()
        ):
            lista_erros.append(
                "Título liquidado vencido"
            )
        return lista_erros

    def tem_inconsistencia(self):

        return len(
            self.inconsistencias()
        ) > 0

class Carteira:

    def __init__(self,nome,direitos):
        self.nome = nome
        self.direitos = direitos

    def valor_total(self):

        # soma o valor de todos os titulos
        return sum(
            item.valor_nominal
            for item in self.direitos
        )

    def taxa_inadimplencia(self):
        total = self.valor_total()

        # evita erro de divisao por zero
        if total == 0:
            return 0

        valor_inadimplente = sum(
            item.valor_nominal
            for item in self.direitos
            if item.status == "inadimplente"
        )

        return (
            valor_inadimplente / total
        ) * 100

    def titulos_vencidos(self):
        return [
            item
            for item in self.direitos
            if item.esta_vencido()
        ]

    def relatorio_por_cedente(self):
        dados = {}

        for item in self.direitos:
            if item.cedente not in dados:
                dados[item.cedente] = {
                    "quantidade":0,
                    "valor_total":0
                }

            dados[item.cedente]["quantidade"] += 1
            dados[item.cedente]["valor_total"] += (
                item.valor_nominal
            )
        return dados

    def inconsistencias(self):
        return [
            item
            for item in self.direitos
            if item.tem_inconsistencia()
        ]