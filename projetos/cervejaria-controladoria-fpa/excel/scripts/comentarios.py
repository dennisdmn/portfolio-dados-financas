# Comentários (notas) nos cabeçalhos de todas as abas-tabela
from openpyxl.comments import Comment

CT1_EXTRA = {
    "CT1_FILIAL": "Filial dona da conta. Vazio = plano compartilhado por todas as filiais (Matriz, Filial e subsidiária).",
    "CT1_CONTA": "Código da conta (chave primária). Máscara 1-2-4-6-9 dígitos; nível 5 (9 dígitos) é analítica e recebe lançamento.",
    "CT1_DESC01": "Descrição da conta. Redutoras começam com (-). Sintéticas em MAIÚSCULAS.",
    "CT1_CLASSE": "Fórmula. 1 = sintética (agrupa); 2 = analítica (recebe lançamento). Definida pelo tamanho do código.",
    "CT1_NORMAL": "Natureza do saldo: 1 = devedora (ativo, custo, despesa); 2 = credora (passivo, PL, receita, redutoras do ativo).",
    "CT1_CTASUP": "Conta superior na hierarquia (FK para CT1_CONTA). Vazio só no nível 1.",
    "CT1_RES": "Código reduzido: atalho numérico único para digitar lançamentos. Só nas analíticas.",
    "CT1_BLOQ": "Conta bloqueada para lançamento: 1 = sim; 2 = não.",
    "CT1_DTEXIS": "Vínculo com Premissas. Data a partir da qual a conta pode receber lançamento.",
    "CT1_ACCUST": "Aceita centro de custo (CTT): 1 = sim (contas de resultado); 2 = não (patrimoniais).",
    "CT1_ACITEM": "Aceita item contábil (CTD = produto): 1 só em receita, deduções, CPV e despesas variáveis de venda (D25 + D31).",
    "CT1_ACCLVL": "Aceita classe de valor (CTH = canal): 1 só em receita, deduções, CPV e despesas variáveis de venda (D25 + D31).",
    "CT1_CTAORC": "Conta orçamentária (FK para ZOC): 'ORC' + conta de 1º grau. Liga o razão ao orçamento (ZOR).",
    "CT1_ZNIVEL": "Fórmula. Nível da conta na hierarquia (1 a 5), pela máscara em Premissas.",
    "CT1_ZTIPO": "Natureza do grupo: Ativo, Passivo, PL ou Resultado. Define quais atributos são obrigatórios.",
    "CT1_ZGRBP": "Linha do BP societário (CPC 26) onde a conta soma. Só patrimoniais. Duplicatas descontadas ficam em empréstimos.",
    "CT1_ZBPGER": "Linha do BP gerencial. Igual ao societário, exceto duplicatas descontadas, que reduzem Clientes (Clientes líquido do desconto).",
    "CT1_ZDFC": "Classe no DFC indireto: caixa, capital de giro, ajuste não caixa, investimento, financiamento ou resultado do período.",
    "CT1_ZDREG": "Linha da DRE gerencial (custeio variável). Subtotais: margem de contribuição após a linha 04; EBITDA após a 08 (grupos 3 a 5).",
    "CT1_ZCOMP": "Comportamento do custo: Variável (muda com o volume), Fixo ou Não se aplica (financeiro e IR).",
    "CT1_ZDRES": "Linha da DRE societária por função (CPC 26), com custo por absorção (CPC 16).",
    "CT1_ZEBITDA": "Tratamento no EBITDA ajustado: Operacional entra; D&A, Financeiro, IR e CSLL e Ajuste não recorrente ficam fora.",
    "CT1_ZIFRS16": "S = conta afetada pelo IFRS 16 (direito de uso, arrendamento, amortização, juros). Permite visão pré-IFRS 16.",
    "Conta superior": "Fórmula (PROCX). Descrição da conta superior, para leitura. Calcula ao abrir no Excel 365.",
    "Visão (árvore)": "Fórmula. Código e descrição recuados pelo nível, para ler o plano como árvore.",
    "Lógica": "Como a conta é usada: origem dos lançamentos e regra de cálculo.",
    "Ctrl: qtd conta": "Controle. Quantas vezes o código aparece. Esperado: 1. Alimenta a Checagem 1.",
    "Ctrl: superior existe": "Controle. 1 se a conta superior existe no cadastro. Alimenta a Checagem 2.",
    "Ctrl: prefixo superior": "Controle. 1 se o código começa pelo código da superior. Alimenta a Checagem 3.",
    "Ctrl: sintética com filha": "Controle. Nas sintéticas, quantas filhas existem (esperado > 0). Alimenta a Checagem 4.",
    "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios nas analíticas. Esperado: 0. Alimenta a Checagem 6.",
    "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Alimenta a Checagem 7.",
    "Ctrl: item/classe D25": "Controle. 1 se item/classe contraria a D25/D31. Esperado: 0. Alimenta a Checagem 8.",
    "Ctrl: CC por tipo": "Controle. 1 se CT1_ACCUST contraria o tipo da conta. Esperado: 0. Alimenta a Checagem 9.",
    "Ctrl: tamanho na máscara": "Controle. 1 se o tamanho do código está na máscara. Alimenta a Checagem 5.",
    "Ctrl: reduzido repetido": "Controle. 1 se o código reduzido se repete. Esperado: 0. Alimenta a Checagem 10.",
}
OUTRAS = {
    "Premissas": {"Nível": "Nível da hierarquia (1 = grupo ... 5 = analítica).",
                  "Tamanho do código": "Quantidade de dígitos do código nesse nível. Editável: muda a máscara de todo o plano.",
                  "Exemplo": "Código de exemplo nesse nível.", "Uso": "Papel do nível no plano."},
    "Dicionario": {"Campo": "Nome técnico do campo na CT1.", "Tipo": "C = caractere; N = numérico; D = data.",
                   "Tam.": "Tamanho no dicionário (SX3).", "Origem": "Padrão do Protheus, customizado (Z) ou definido no modelo v0.1.",
                   "Descrição": "Significado do campo.", "Valores / regra": "Valores permitidos ou regra de preenchimento."},
    "Checagens": {"#": "Número da checagem.", "Teste": "O que é verificado.",
                  "Resultado": "Vínculo com a aba CT1: quantidade de casos que falham.",
                  "Esperado": "Valor esperado do resultado (entrada).",
                  "Status": "OK = resultado igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.",
                  "Como ler": "Interpretação do resultado e o que corrigir."},
    "Decisoes": {"#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
                 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
                 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."},
}

def aplicar(wb, dic_ct1):
    def nota(cell, texto):
        c = Comment(texto, "Modelo"); c.width, c.height = 320, 110
        cell.comment = c
    ws = wb["CT1"]
    for cell in ws[1]:
        txt = CT1_EXTRA.get(cell.value) or dic_ct1.get(cell.value)
        assert txt, f"sem comentário: {cell.value}"
        nota(cell, txt)
    hr = {"Premissas": 3}
    for aba, mapa in OUTRAS.items():
        w = wb[aba]
        for cell in w[hr.get(aba, 1)]:
            if cell.value:
                assert cell.value in mapa, (aba, cell.value); nota(cell, mapa[cell.value])
    w = wb["Dominios"]
    for cell in w[1]:
        if cell.value:
            nota(cell, f"Valores permitidos para {cell.value} (lista de validação na aba CT1). " + dic_ct1.get(cell.value, ""))
