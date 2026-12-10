# Cenas do video 25 MODELADO (Tiao Conversa: Depois Que Voce Aprende Economia, Ninguem Te Faz de Bobo).
# Roteiro: roteiros/25-aprende-economia.md. 10/12/2026: modelo Fundamentos de Graham «Depois que Voce Aprende Economia Ninguem Consegue
# te Fazer de Idiota», dBlRSjMnqdU, 206 mil views, 15,5x (ficha 25-preparo.md).
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus; a RÉGUA DO BANCO CENTRAL (poupanca, taxa basica, 3% em vermelho), a
# primeira linha do contrato, as contas (30 mil, 600 mil, 7,2 milhoes) e o CARTAO DE VISITA VIRADO com os quatro truques sao motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import VAZIO
from fabrica.videos.v13.cenas import GILMAR
from fabrica.videos.v16.cenas import IMG as _I16
from fabrica.videos.v19.cenas import RENATO
from fabrica.videos.v24.cenas import IMG as _I24, GOLPISTA, GARAGISTA, LURDES

RUA = "portaria-balcao"
IMG = {k: _I24[k] for k in ("portaria", "portaria-balcao", "copa-funcionarios", "quintal-interior")}
IMG["garagem-noite"] = _I16["garagem-noite"]
_T = "tiao-ficha-oficial.jpg"
KAUA = "Kaua, " + GARAGISTA
IMG.update({
 "meta-primeira-folha":  ("meta", _T, "cf:portaria-balcao"),
 "meta-relogio-dourado": ("meta", _T, "cf:portaria-balcao"),
 "meta-garantido-quem":  ("meta", _T, "cf:portaria-balcao"),
 "meta-wagner-sai":      ("meta", _T, "cf:portaria"),
 "meta-tiao-cartao":     ("meta", _T, "cf:portaria-balcao"),
 "meta-kaua-placar":     ("meta", "nenhuma", "cf:copa-funcionarios"),
 "meta-kaua-cabisbaixo": ("meta", _T, "cf:copa-funcionarios"),
 "meta-gilmar-noite":    ("meta", _T, "cf:portaria"),
 "meta-casa-mae":        ("meta", "nenhuma", "cf:quintal-interior"),
 "meta-kaua-pagou":      ("meta", _T, "cf:copa-funcionarios"),
 "meta-gilmar-caneta":   ("meta", _T, "cf:copa-funcionarios"),
 "meta-gilmar-alfinete": ("meta", "nenhuma", "cf:copa-funcionarios"),
 "meta-guincho":         ("meta", _T, "cf:garagem-noite"),
})
PEDIDO = {
 "meta-primeira-folha": f"10 a.m., the porter's desk of an elegant building. {GOLPISTA}, smiles across the desk; {GILMAR}, holds a pen "
                        "in the air, stopped; Tiao (the man from the reference, doorman uniform) reads the first page of a contract, "
                        "serious. No readable text.",
 "meta-relogio-dourado": f"The porter's desk of an elegant building. {GOLPISTA}, looks at a golden wristwatch, impatient; Tiao (the man "
                         "from the reference) takes an old calculator from under the desk. No readable text.",
 "meta-garantido-quem": f"The porter's desk of an elegant building. Tiao (the man from the reference), phone in hand, faces {GOLPISTA}, "
                        f"over the desk, both serious; {GILMAR}, between them, looks from one to the other. The screen is NOT visible. "
                        "No readable text.",
 "meta-wagner-sai": f"The marble lobby of an elegant building. {GOLPISTA}, closes his leather folder with a smile and walks to the glass "
                    f"door; {LURDES}, stops her mop; Tiao (the man from the reference) behind the desk, red-faced, a business card in "
                    "his hand. No readable text.",
 "meta-tiao-cartao": "Afternoon, the porter's desk of an elegant building. Tiao (the man from the reference, doorman uniform) alone, "
                     "looking at a business card next to his phone, thoughtful. The screen is NOT visible. No readable text.",
 "meta-kaua-placar": f"A staff break room in a basement. {KAUA}, stands with his back to a cork board with colored pins, staring at his "
                     "phone, anxious. The screen is NOT visible. No readable text.",
 "meta-kaua-cabisbaixo": f"A staff break room in a basement. {KAUA}, sits with his head down at a formica table; Tiao (the man from the "
                         "reference) stands beside him holding two cups of coffee. No readable text.",
 "meta-gilmar-noite": f"Night, the porter's desk of an elegant building, the dark street behind the glass. {GILMAR}, in uniform, talks "
                      "seriously with Tiao (the man from the reference). No readable text.",
 "meta-casa-mae": "FLASHBACK in warm faded colors, sunny day, a simple countryside house with a brand-new red tile roof, a clean yard, "
                  "nobody around. No readable text.",
 "meta-kaua-pagou": f"A staff break room in a basement. {KAUA}, grinning, shows his phone to two coworkers in uniforms; Tiao (the man from "
                    "the reference) watches from the door, worried. The screen is NOT visible. No readable text.",
 "meta-gilmar-caneta": f"Night in a staff break room. {GILMAR}, hands a desk pen back to Tiao (the man from the reference) across the "
                       "table, a sad small smile. No readable text.",
 "meta-gilmar-alfinete": f"Night in a staff break room. {GILMAR}, looks at his phone for a long time, calm, a small green pin in his "
                         "other hand, a cork board behind him. The screen is NOT visible. No readable text.",
 "meta-guincho": f"5 a.m., still dark, the underground garage of an elegant building: a tow truck backing in toward a black pickup truck. "
                 f"{RENATO}, in a bathrobe and barefoot, hair messy, grips the arm of Tiao (the man from the reference, doorman uniform), "
                 "whispering, scared. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Depois Que Você Aprende Economia, Ninguém Te Faz de Bobo"
MODELO = {"id": "dBlRSjMnqdU", "canal": "@fundamentosdegraham", "vezes": 15.5}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "3% AO MÊS GARANTIDO?"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("3% AO MÊS GARANTIDO?", "GARANTIDO?", "amarelo"), "B": ("ELE QUASE ASSINOU", "ASSINOU", "amarelo"),
               "C": ("QUEM PAGA OS 3%?", "QUEM PAGA", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "*3% ao mês*|garantido.|Mas a 1.ª linha dizia:|*PODE PERDER TUDO*."
REELS_EMOJI = "1f928"
PUBLICA = "2027-01-08 10:00"
PUBLICA_TXT = "sexta, 08/01, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "quarta, 06/01 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2027-01-06T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a ESQUERDA, o homem simples sentado, assustado, diante da mesa; ao centro, o
# vendedor de terno sorrindo, caneta e contrato; por BAIXO da mesa, a mao dele passa dinheiro para uma fila de gente sorrindo a direita;
# o texto grande no alto a esquerda).
CAPA = (_T, f"Flat 2D cartoon, the bright marble lobby of an elegant building, a white porter's desk. LEFT: {GILMAR}, sits worried at "
            f"the desk in front of a contract. CENTER: {GOLPISTA}, grins widely, pointing a pen at the contract; UNDER the desk his other "
            "hand secretly passes banknotes to a line of smiling people on the RIGHT. Tiao (the man from the reference, doorman uniform) "
            "stands behind Gilmar, one hand on his shoulder, frowning at the contract. Leave the TOP LEFT empty for the title text.",
        "debaixo-da-mesa")
CAPAS_TESTE = [
    ("nenhuma", "Alert mood, dark background: a wooden ruler lying on a counter with three marks glowing, the last one far away and red; "
                "a golden lapel pin and a leather folder beside it. Leave the top third empty for the title text.", "regua-vermelha"),
    (_T, f"DRAMA mood, the porter's desk of an elegant building: {GILMAR}, holds a pen above a contract, hopeful; Tiao (the man from the "
         "reference) puts his hand flat over the paper, serious; a man's golden lapel pin shines in the foreground. Leave the top third "
         "empty for the title text.", "mao-no-contrato"),
]
DESC = ("Dez da manhã, na portaria: um homem de terno azul e broche dourado oferece ao Gilmar, que ganhou um milhão no bolão, três por "
        "cento ao mês «garantido». O Gilmar já está de caneta na mão. O Tião lê a primeira linha do contrato.\n\n"
        "Neste vídeo: a régua do Banco Central (a taxa básica de 13,75% ao ano, a poupança e os 3% prometidos), quanto alguém teria de "
        "tirar de algum lugar para pagar isso aos vinte do bolão, o golpe que a Lei 1.521 de 1951 chama de «bola de neve», o alerta da "
        "Comissão de Valores Mobiliários sobre promessas de rendimento acima do mercado, a garantia que existe de verdade (Fundo "
        "Garantidor de Créditos, até R$ 250 mil por CPF em cada instituição) e os quatro truques do broche dourado. A história é ficção; "
        "as leis e as taxas são as oficiais.")
TAGS = ["pirâmide financeira", "golpe do investimento", "rendimento garantido", "como não cair em golpe", "economia básica",
        "educação financeira", "Selic", "Tião Poupador"]
PERGUNTA = "Qual foi a proposta boa demais que já chegou para você? Escreve a primeira frase que te disseram."
GIF = "foto"
PLAYLIST = "tiao-conversa"
