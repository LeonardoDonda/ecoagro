#A unica solucao que eu achei foi criando o arquivo validadores.py para realizar a validacao do CPF/CNPJ

import re

def limpar_documento(documento):

    # remove qualquer caractere que nao seja numero
    # Ex.: 123.456.789-00 -> 12345678900
    return re.sub(r"\D", "", str(documento))

def validar_cpf(cpf):
    cpf = limpar_documento(cpf)

    # limita CPF em 11 digitos
    if len(cpf) != 11:
        return False

    # evita sequencias invalidas como:
    # 11111111111
    # 00000000000
    if cpf == cpf[0] * 11:
        return False
    
    # --------------------------
    # calculo do primeiro digito
    # --------------------------

    soma = 0

    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    digito = (soma * 10) % 11

    if digito == 10:
        digito = 0

    if digito != int(cpf[9]):
        return False

    # -------------------------
    # calculo do segundo digito
    # -------------------------

    soma = 0

    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    digito = (soma * 10) % 11

    if digito == 10:
        digito = 0

    if digito != int(cpf[10]):
        return False

    return True

def validar_cnpj(cnpj):
    cnpj = limpar_documento(cnpj)

    # limita em 14 digitos
    if len(cnpj) != 14:
        return False

    # evita numeros repetidos
    if cnpj == cnpj[0] * 14:
        return False

    # pesos utilizados no primeiro calculo
    pesos1 = [5,4,3,2,9,8,7,6,5,4,3,2]

    soma = 0

    for i in range(12):
        soma += int(cnpj[i]) * pesos1[i]

    resto = soma % 11

    if resto < 2:
        digito1 = 0
    else:
        digito1 = 11 - resto

    if digito1 != int(cnpj[12]):
        return False

    # pesos utilizados no segundo calculo
    pesos2 = [6,5,4,3,2,9,8,7,6,5,4,3,2]
    soma = 0

    for i in range(13):
        soma += int(cnpj[i]) * pesos2[i]

    resto = soma % 11

    if resto < 2:
        digito2 = 0
    else:
        digito2 = 11 - resto

    if digito2 != int(cnpj[13]):
        return False

    return True

def validar_documento(documento):
    documento = limpar_documento(documento)

    # identifica automaticamente o CPF ou CNPJ
    if len(documento) == 11:
        return validar_cpf(documento)

    if len(documento) == 14:
        return validar_cnpj(documento)

    return False