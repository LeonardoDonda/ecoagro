1. No Bloco 1, quais problemas você encontrou nos dados? Liste cada um e descreva exatamente como tratou e por quê tomou essa decisão.
R: Resposta será formada da seguinte forma, primeiro o problema, depois a solução e depois o porque.
Erro: Encontrei cabeçalho repetido. 
    Solução: remoção dos cabeçalhos repetidos e reportado o erro. 
        Motivo: essa linha causaria erro no código.

Erro: Registros duplicados. 
    Solução: remoção utilizando drop_duplicates().
        Motivo: valores duplicados causariam um erro no resultado final

Erro: Campos sem valores nominais. 
    Solução: substituir valores nulos por zero e reportar o erro.
        Motivo:  preferi manter e apenas sinalizar por precaução.

Erro: Documentos inválidos
    Solução: manter o registro e apenas marcar com documento_invalido=true.
        Motivo: o exercicio diz que tem que manter e apenas reportar.

Erro: Datas estavam formato de texto
    Solução:  converter para data usando pd.to_datetime().
        Motivo: mais fácil de comparar com outros casos.

2. Explique o algoritmo que você implementou para validar CPF e CNPJ. Como funciona o cálculo dos dígitos verificadores em cada caso?
R: A única solução que encontrei foi criar um arquivo a mais chamado "validadores.py" para fazer a verifcação de CPF/CNPJ. O enunciado não dizia nada sobre ser permitido ou não a criação de um arquivo a mais. 
O primeiro passo é o tratamento do documento removendo caracteres que possam atrapalhar como pontos, barras ou traços. Também adiconei a opção de não ter o mesmo número durante todo o CPF/CNPJ para que não se crie um registro 'falso'. Depois implementei a forma como cada um é calculado e adicionei os pesos necessários para o programa calcular o CNPJ. Caso os dois primeiros digitos sejam iguais aos dois, o campo é validado.

3. Quais inconsistências lógicas entre campos você implementou no Bloco 3 e no método tem_inconsistencia()? Por que escolheu essas e não outras?
R: Irei explicar exatamente da mesma forma que expliquei no primeiro enunciado.
Inconsistência: valor nominal menor ou igual a 0.
    Motivo: titulos financeiros tem valor positivo.

Inconsistência: data de aquisição posterior a data de vencimento.
    Motivo: não tem explicação você comprar um título pós vencimento.

Inconsistência: título com marca de liquidado e vencido.
    Motivo: títulos liquidados não devem ter a situação vencida.

4. No método taxa_inadimplencia() da classe Carteira, o que acontece se a carteira estiver vazia? Como você tratou esse caso?
R: Geraria o erro pois divisão por 0 será 0 e ali o código retornaria erro. Para evitar esse tipo de erro coloquei um bloqueio para que caso a carteira retorne 0%, ela apenas encerraria a execução e explicaria o motivo.

5. Se você precisasse adaptar este pipeline para rodar diariamente de forma automatizada, o que mudaria na sua implementação?
R: Separaria em modelos menores e mais simples, criaria diferentes caminhos para a cada resultado, logs mais detalhados, adiconaria exceções, adicionaria orquestradores como Apache Airflow, testes automatizados e salvaria num banco de dados todos os valores processados.

6. Se a carteira tivesse 10 milhões de linhas, o que mudaria na sua abordagem de leitura, validação e geração do relatório?
R: A maior preocupação seria o uso de memória para isso a empresa teria que ter um cluster apropriado pra tal quantidade. Mas para otimizar o processo para 10 milhões de linhas eu rodaria e paralelo, evitaria loops, separaria os blocos em partes menores e salvaria cada etapa que o código fosse finalizando.