# Cenas do video 21 MODELADO (longo so motion: O Tiao Achou o Caderno do Avo. Ele Guardou Dinheiro Ate no Confisco).
# Roteiro: roteiros/21-caderno-do-avo.md. 10/12/2026: modelo POV Investimento «POV: Voce Achou o Caderno do Seu Avo, Ele Depositou Ate
# no Confisco do Collor», 89 mil views, 27,4x (ficha 21-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com gente e as capas saem da Manus.
# As paginas do caderno que viram (o ano, o nome do dinheiro, um deposito; a linha de tinta preta) e as contas sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import VAZIO

IMG = {}
IMG["cozinha-interior"] = ("cf", "", "Early morning, a very simple kitchen in a small house in the Brazilian countryside: a rustic wooden "
                           "table, an old wood stove, a window showing a dirt road, a yellow bulb." + VAZIO)
IMG["oficina-avo"] = ("cf", "", "FLASHBACK in old sepia colors, a small carpenter workshop: a wooden workbench with hand tools, wood "
                      "shavings on the floor, two unfinished wooden chairs." + VAZIO)
IMG["praca-banco"] = ("cf", "", "FLASHBACK in warm faded colors, the small square of a countryside town with a simple bank branch with a "
                      "BLANK sign (no letters), a bench and a tree." + VAZIO)
IMG["quintal-interior"] = ("cf", "", "Sunny Sunday, the front of a simple countryside house with a low wooden gate, a dirt road and a "
                           "mango tree." + VAZIO)
IMG["rodoviaria-noite"] = ("cf", "", "Night, a small bus station in a Brazilian city, a long-distance bus with its door open, yellow "
                           "lights." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_J = "jessica-ficha.jpg"
NAIR = ("Dona Nair, Tiao's mother: Brazilian woman about 67, brown skin, grey hair in a bun, ROUND glasses, a tape measure around her "
        "neck, a simple dress")
AVO = ("Seu Sebastiao, Tiao's grandfather: Brazilian man about 55, brown skin, short grey hair, a button shirt, thick hands of a "
       "carpenter, a carpenter pencil behind his ear")
AVO_VELHO = AVO.replace("about 55", "about 70").replace("short grey hair", "white hair, a straw hat")
DITO = ("Tio Dito: Brazilian man about 60, brown skin, thin grey moustache, a plaid shirt, shy")
IMG.update({
 "meta-caderno-mesa":  ("meta", _T, "cf:cozinha-interior"),
 "meta-onibus-ida":    ("meta", _T, "cf:rodoviaria-noite"),
 "meta-nair-caixa":    ("meta", _T, "cf:cozinha-interior"),
 "meta-avo-cama":      ("meta", "nenhuma", "cf:oficina-avo"),
 "meta-avo-cadeiras":  ("meta", "nenhuma", "cf:oficina-avo"),
 "meta-bala-coco":     ("meta", "nenhuma", "cf:praca-banco"),
 "meta-nair-cafe":     ("meta", _T, "cf:cozinha-interior"),
 "meta-onibus-sinal":  ("meta", _T, "cf:rodoviaria-noite"),
 "meta-nair-chora":    ("meta", _T, "cf:cozinha-interior"),
 "meta-liga-dito":     ("meta", _T, "cf:quintal-interior"),
 "meta-dito-portao":   ("meta", "nenhuma", "cf:quintal-interior"),
 "meta-onibus-volta":  ("meta", _T, "cf:rodoviaria-noite"),
})
PEDIDO = {
 "meta-caderno-mesa": "Early morning, a rustic wooden table in a simple countryside kitchen. Tiao (the man from the reference, t-shirt) "
                      "sits reading an old worn hardcover notebook taken from a handmade wooden box, moved, one hand on his mouth. The "
                      "pages show only blurry lines, NO readable text.",
 "meta-onibus-ida": "Night, a small bus station. Tiao (the man from the reference, t-shirt, a backpack) climbs into a long-distance bus, "
                    "serious and anxious. No readable text.",
 "meta-nair-caixa": f"A simple countryside kitchen. {NAIR}, pushes a handmade wooden box with two carved initials on the lid toward "
                    "Tiao (the man from the reference), who looks at it, surprised. No readable text except the two carved letters S R.",
 "meta-avo-cama": f"FLASHBACK in old sepia colors, 1990, a simple bedroom. {AVO}, sits alone on the edge of a bed, silent and sad, "
                  "holding a closed notebook. No readable text.",
 "meta-avo-cadeiras": f"FLASHBACK in old sepia colors, a carpenter workshop in the morning. {AVO}, counts a few banknotes on the "
                      "workbench, separating a small part, while a customer carries two new wooden chairs away. No readable text.",
 "meta-bala-coco": f"FLASHBACK in warm faded colors, 2004, a small town square. {AVO_VELHO}, coming out of a bank, gives a candy to a "
                   "Brazilian boy about 8 years old in shorts, who smiles. No readable text.",
 "meta-nair-cafe": f"Morning, a simple countryside kitchen. {NAIR}, pours coffee into a mug while Tiao (the man from the reference) reads "
                   "the old notebook at the table, thoughtful. No readable text.",
 "meta-onibus-sinal": "Inside a long-distance bus, daylight, a dirt road through the window. Tiao (the man from the reference) types on "
                      "his phone, calm. The screen is NOT visible. No readable text.",
 "meta-nair-chora": f"A simple countryside kitchen. {NAIR}, stands behind Tiao (the man from the reference), one hand on his shoulder, "
                    "the other on her mouth, eyes full of tears; Tiao looks at an open old notebook. No readable text.",
 "meta-liga-dito": f"Morning, in front of a simple countryside house. Tiao (the man from the reference) talks on the phone, serious and "
                   f"emotional; {NAIR}, waits at the kitchen door, anxious. No readable text.",
 "meta-dito-portao": f"Sunday noon, outside a low wooden gate of a simple countryside house. {DITO}, holds a paper bag of bread, without "
                     f"courage to knock; {NAIR}, comes from the house carrying a plate, opening the gate with a small smile. No readable text.",
 "meta-onibus-volta": "Night inside a long-distance bus. Tiao (the man from the reference) holds a handmade wooden box on his lap and looks "
                      "at his vibrating phone, surprised. The screen is NOT visible. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "O Tião Achou o Caderno do Avô. Ele Guardou Dinheiro Até no Confisco"
MODELO = {"id": "3bM2XIQ7lAc", "canal": "@povinvestimento", "vezes": 27.4}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "GUARDOU ATÉ NO CONFISCO"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("GUARDOU ATÉ NO CONFISCO", "CONFISCO", "amarelo"), "B": ("O CADERNO DO MEU AVÔ", "AVÔ", "amarelo"),
               "C": ("MARÇO DE 1990", "1990", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "O avô *GUARDOU DINHEIRO*|até no *CONFISCO*|de 1990.|Olha o que ele escreveu!"
REELS_EMOJI = "1f62e"
PUBLICA = "2027-01-02 17:00"
PUBLICA_TXT = "sábado, 02/01, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "quinta, 31/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-31T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a DIREITA, em primeiro plano, ele sentado num caixote com a caixa aberta no
# colo, lendo o caderno, calmo e com meio sorriso, o carro velho atras; a ESQUERDA, ao fundo, homens desesperados com contas compridas
# na frente de uma picape nova).
CAPA = (_T, "Flat 2D cartoon, sunny day in a simple workshop with an open garage door. RIGHT foreground: Tiao (the man from the reference) "
            "sits on a wooden crate with a handmade wooden box open on his lap, reading an old worn notebook, calm with a half smile; an "
            "old small square WHITE car behind him. LEFT background: two desperate men holding very long paper bills in front of a shiny "
            "new pickup truck. Leave the TOP-LEFT area empty for the title text.", "caixote-e-caderno")
CAPAS_TESTE = [
    ("nenhuma", "DRAMA mood, sepia flashback: an old carpenter's hand writing with a black pen in an old notebook under a lamp, a carpenter "
                "pencil beside it, the lines blurry with NO readable text. Leave the top third empty for the title text.", "mao-do-avo"),
    (_T, "Emotional mood, a simple countryside kitchen: Tiao (the man from the reference) holds the open old notebook against his chest, "
         "eyes wet, a handmade wooden box on the table. Leave the top third empty for the title text.", "caderno-no-peito"),
]
DESC = ("Cinco da manhã, numa mesa de madeira do interior: a caixa que o avô do Tião fez à mão, e dentro um caderno com um depósito em "
        "cada mês desde 1985. Em março de 1990, no mês do confisco da poupança (Plano Collor), uma linha com outra caneta: «Prenderam o "
        "que eu tinha. A minha mão eles não prenderam.»\n\n"
        "Neste vídeo: a décima parte que um carpinteiro de dois salários guardou por 23 anos, o que diz a Lei 8.024/1990 e a Lei "
        "9.069/1995 (o real desde 1.º de julho de 1994), por que a gente aprende dinheiro olhando (Bandura, 1961) e quanto tempo um hábito "
        "leva para ficar automático (Lally e outros, 2010). E a linha de 1996 que ninguém da família conhecia.")
TAGS = ["confisco da poupança", "plano collor", "caderno do avô", "guardar dinheiro", "um décimo do salário", "hábito de poupar",
        "história de família", "educação financeira", "Tião Poupador"]
PERGUNTA = "Quem da sua família te ensinou dinheiro sem nunca falar de dinheiro? Escreve só o grau: avô, avó, mãe, pai, tio."
GIF = "foto"
