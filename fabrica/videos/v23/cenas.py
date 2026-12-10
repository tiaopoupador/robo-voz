# Cenas do video 23 MODELADO (Tiao Conversa: Quanto R$ 1 Milhao Te Paga Por Mes? (A Conta de Verdade)).
# Roteiro: roteiros/23-um-milhao-por-mes.md. 10/12/2026: modelo da agenda Fala Barsi 13y6cxNz96A (virou privado); estudado no lugar o
# Prosa que Rende «Quase o dobro: um milhao rende R$ 9.200...», 8PJBap1czs4, 11,8x (ficha 23-preparo.md).
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus; os TRES ANIVERSARIOS (bolo com 1, 5 e 10 velas, a tela do banco sempre
# R$ 1.000.000 e o carrinho de compras que encolhe), a regua do imposto e as contas sao motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3
from fabrica.videos.v09.cenas import VAZIO
from fabrica.videos.v13.cenas import GILMAR
from fabrica.videos.v16.cenas import SINDICO
from fabrica.videos.v22.cenas import IMG as _I22

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG["portaria-balcao"] = _I22["portaria-balcao"]
IMG["sitio"] = ("cf", "", "Sunny morning, a simple small farm in the Brazilian countryside: a white house with a long porch, a wooden "
                "fence, an empty corral, green hills." + VAZIO)
IMG["quartinho"] = ("cf", "", "FLASHBACK in warm faded colors, a small simple back bedroom in a city house: a single bed, a bedside "
                    "table with many medicine boxes, a small window." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
OSVALDO = ("Seu Osvaldo, the building manager's brother: Brazilian man about 63, light tanned skin, white hair, no glasses, a plaid "
           "flannel shirt, strong hands of a farmer")
PAI = ("an old Brazilian man about 74, light skin, thin white hair, a worn cardigan, sitting alone, sad")
IMG.update({
 "meta-balcao-celular":  ("meta", _T, "cf:portaria-balcao"),
 "meta-calculadora":     ("meta", _T, "cf:portaria-balcao"),
 "meta-osvaldo-tela":    ("meta", "nenhuma", "cf:sitio"),
 "meta-aurelio-le":      ("meta", _T, "cf:portaria-balcao"),
 "meta-pai-quarto":      ("meta", "nenhuma", "cf:quartinho"),
 "meta-aurelio-liga":    ("meta", _T, "cf:portaria-balcao"),
 "meta-osvaldo-aceita":  ("meta", "nenhuma", "cf:sitio"),
 "meta-bom-dia":         ("meta", _T, "cf:portaria-balcao"),
 "meta-gilmar-papel":    ("meta", _T, "cf:portaria-balcao"),
})
PEDIDO = {
 "meta-balcao-celular": f"7 a.m. in the lobby of an elegant building. {SINDICO}, tired eyes, pushes his phone across the porter's desk; "
                        "Tiao (the man from the reference), behind the desk, holds an old calculator. The screen is NOT visible. No readable text.",
 "meta-calculadora": f"The porter's desk of an elegant building. Tiao (the man from the reference) types on an old calculator, focused; "
                     f"{SINDICO}, watches over the desk, anxious. No readable text.",
 "meta-osvaldo-tela": f"Morning on the porch of a simple small farm. {OSVALDO}, looks at his phone with a big satisfied smile. The screen "
                      "is NOT visible. No readable text.",
 "meta-aurelio-le": f"The porter's desk of an elegant building. {SINDICO}, glasses on the tip of his nose, reads a calculator, one hand on "
                    "his chin, worried; Tiao (the man from the reference) beside him with a mug of coffee. No readable text.",
 "meta-pai-quarto": f"FLASHBACK in warm faded colors, a small back bedroom with medicine boxes on the bedside table. {PAI}, on the edge "
                    "of the bed, looks at the window. No readable text.",
 "meta-aurelio-liga": f"The lobby of an elegant building. {SINDICO}, talks on the phone with wet eyes, one hand on the porter's desk; Tiao "
                      "(the man from the reference) behind the desk, quiet. No readable text.",
 "meta-osvaldo-aceita": f"Sunny morning at a small farm. {OSVALDO}, shakes hands with a younger man in a cap at the wooden fence, both "
                        "smiling, an empty corral behind. No readable text.",
 "meta-bom-dia": f"Morning in the lobby of an elegant building. {SINDICO}, finally smiling, waves good morning; Tiao (the man from the "
                 "reference) raises his mug of coffee behind the porter's desk. No readable text.",
 "meta-gilmar-papel": f"6:30 a.m., the glass door of an elegant building lobby. {GILMAR}, pale, holds a crumpled small paper; Tiao (the man "
                      "from the reference) arrives with a backpack and stops, surprised. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Quanto R$ 1 Milhão Te Paga Por Mês? (A Conta de Verdade)"
MODELO = {"id": "13y6cxNz96A", "canal": "@falabarsi", "vezes": 37.0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "1 MILHÃO, SÓ R$ 5.500?"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("1 MILHÃO, SÓ R$ 5.500?", "R$ 5.500?", "amarelo"), "B": ("A TELA MOSTRA R$ 9.100", "R$ 9.100", "amarelo"),
               "C": ("PAROU CEDO DEMAIS?", "CEDO DEMAIS?", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "*1 MILHÃO* rende|*R$ 9.100* por mês.|Mas só uma parte|é sua *PARA SEMPRE*."
REELS_EMOJI = "1f914"
PUBLICA = "2027-01-05 10:00"
PUBLICA_TXT = "terça, 05/01, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "domingo, 03/01 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2027-01-03T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo estudado (o texto grande a ESQUERDA, em tres linhas; a DIREITA, um homem pensativo
# com a mao no queixo, a outra mao aberta; fundo escuro com luz azul).
CAPA = (_T, "Flat 2D cartoon on a dark blue background with soft light. RIGHT half: Tiao (the man from the reference), close-up from the "
            "chest up, pensive, one hand on his chin and the other hand open as if explaining, an old calculator in front of him. Leave "
            "the whole LEFT half empty for the title text.", "mao-no-queixo")
CAPAS_TESTE = [
    ("nenhuma", "Alert mood, a dark background: a big birthday cake with ten lit candles next to a phone showing only a long row of "
                "zeros, and a shopping cart half empty beside it. Leave the top third empty for the title text.", "bolo-dez-velas"),
    (_T, f"DRAMA mood, the lobby of an elegant building at dawn: {SINDICO}, shows his phone to Tiao (the man from the reference) behind the "
         "porter's desk, both serious. The screen is NOT visible. Leave the top third empty for the title text.", "sindico-e-tiao"),
]
DESC = ("Sete da manhã, na portaria: o irmão do síndico vendeu o sítio da família por um milhão e a tela do banco mostra «rendimento "
        "estimado: R$ 9.100 por mês». Ele quer parar de trabalhar amanhã. O Tião faz a conta na calculadora da portaria.\n\n"
        "Neste vídeo: a taxa básica de juros de hoje (13,75% ao ano, Banco Central), o imposto da Lei 11.033 (de 22,5% a 15%), a inflação "
        "oficial de 4,63% em 12 meses, o mesmo milhão no 1.º, no 5.º e no 10.º ano, o ganho de verdade que não encolhe (uns R$ 5.500 por "
        "mês), o que aconteceu em 2020 com a taxa a 2%, e a garantia de R$ 250 mil por banco. Os números são o cenário de dezembro de 2026, "
        "não promessa.")
TAGS = ["quanto rende 1 milhão", "viver de renda", "viver de juros", "1 milhão por mês", "renda passiva", "aposentadoria",
        "inflação", "educação financeira", "Tião Poupador"]
PERGUNTA = "Se você tivesse um milhão hoje, pararia de trabalhar? Escreve só sim ou não."
GIF = "foto"
PLAYLIST = "tiao-conversa"
