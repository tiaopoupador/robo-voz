# Cenas do video 18 MODELADO (Tiao Conversa: Quase Ninguem no Brasil Chega aos R$ 100 Mil Guardados (Quem Faz Isso, Chega)).
# Roteiro: roteiros/18-cem-mil.md. 10/12/2026: modelo Conversa com Barsi «Quase Ninguem no Brasil Chega aos R$ 100 Mil Guardados»,
# 727 mil views, 26,4x (ficha 18-preparo.md).
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus; a escada de cinco degraus (um boneco em cada) e as contas sao motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v16.cenas import IMG as _I16
from fabrica.videos.v17.cenas import IMG as _I17

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG.update({k: _I9[k] for k in ("rua-tiao",)})
IMG["portao-tiao"] = _I16["portao-tiao"]
IMG["cozinha-cida"] = _I17["cozinha-cida"]
IMG["costura-noite"] = ("cf", "", "FLASHBACK in warm faded colors, night, a small simple room: an old black sewing machine under a lamp, fabric "
                        "pieces, a wedding dress half sewn on a mannequin." + VAZIO)
IMG["telhado"] = ("cf", "", "FLASHBACK in warm faded colors, the clay tile roof of a small simple house in Brazil, a ladder against the "
                  "wall, a few new tiles stacked on the ground." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_C = "cida-ficha.jpg"
_JC = "jessica-ficha.jpg + cida-ficha.jpg + tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
GENRO = "a smooth young man about 35, light skin, slicked hair, a shiny blue shirt, a glossy brochure in his hand"
COMADRE = "an old Brazilian lady about 68, dark skin, short white hair, a flowered blouse"
MARTA = "Marta, Dona Cida's niece: Brazilian woman about 40, brown skin, black hair in a ponytail, a white blouse"
IMG.update({
 "meta-tela":          ("meta", _JC, "cf:cozinha-cida"),
 "meta-oculos":        ("meta", _JC, "cf:cozinha-cida"),
 "meta-cida-jovem":    ("meta", _C,  "cf:costura-noite"),
 "meta-geladeira":     ("meta", _T,  "cf:rua-tiao"),
 "meta-folheto":       ("meta", _C,  "cf:cozinha-cida"),
 "meta-costura-banco": ("meta", _C,  "cf:rua-tiao"),
 "meta-telhado":       ("meta", _C,  "cf:telhado"),
 "meta-marta":         ("meta", _C,  "cf:cozinha-cida"),
 "meta-devolve":       ("meta", _C,  "cf:cozinha-cida"),
 "meta-degrau-um":     ("meta", "jessica-ficha.jpg", "cf:rua-tiao"),
 "meta-janela":        ("meta", "jessica-ficha.jpg + cida-ficha.jpg", "cf:rua-tiao"),
 "meta-valeria-noite": ("meta", _V,  "cf:portao-tiao"),
})
PEDIDO = {
 "meta-tela": "Sunday afternoon, an old kitchen with a red checkered tablecloth. Dona Cida (the old lady from the second reference) turns "
              "her phone screen toward Jessica (the young woman from the first reference), who covers her mouth with her hand, amazed; "
              "Tiao (the man from the third reference) sits beside them with a coffee cup. The phone screen is NOT visible. No readable text.",
 "meta-oculos": "The same old kitchen. Dona Cida (the old lady from the second reference) takes off her glasses and cleans them on her "
                "blouse, calm and wise; Jessica (the young woman from the first reference) still astonished; Tiao (the man from the third "
                "reference) smiles. No readable text.",
 "meta-cida-jovem": "FLASHBACK in warm faded colors, night. Dona Cida from the reference but about 35 years old (dark hair, no wrinkles), "
                    "sewing a wedding dress on an old black sewing machine under a lamp, tired but focused. No readable text.",
 "meta-geladeira": "A small simple kitchen. Tiao (the man from the reference, mustard polo) pays a repair technician in cash at the kitchen "
                   "door, next to an old open refrigerator, calm. No readable text.",
 "meta-folheto": f"FLASHBACK in slightly faded colors, the old kitchen with the red checkered tablecloth. {GENRO}, shows the brochure "
                 f"to Dona Cida (the old lady from the reference) and to {COMADRE}, who looks excited; Dona Cida looks suspicious over "
                 "her glasses. No readable text.",
 "meta-costura-banco": "FLASHBACK in warm faded colors, a sunny street. Dona Cida from the reference, about 45 years old, receives a few "
                       "banknotes from a client at her gate, holding a hemmed pair of trousers, a handbag on her arm, ready to go to the "
                       "bank. No readable text.",
 "meta-telhado": "FLASHBACK in warm faded colors. Dona Cida from the reference, about 55 years old, pays a roofer standing next to a "
                 "ladder, serious and satisfied. No readable text.",
 "meta-marta": f"The old kitchen with the red checkered tablecloth. Dona Cida (the old lady from the reference) on the phone, next to "
               f"{MARTA}, who looks at the phone with her, attentive. No readable text.",
 "meta-devolve": f"FLASHBACK in slightly faded colors, the old kitchen. Dona Cida (the old lady from the reference) calmly hands the "
                 f"glossy brochure back to {GENRO}, and opens the door for him to leave. No readable text.",
 "meta-degrau-um": "Morning inside a city bus. Jessica (the young woman from the reference) looks at her glittery phone with a proud "
                   "small smile. The screen is NOT visible. No readable text.",
 "meta-janela": "A colorful Brazilian residential street. Jessica (the young woman from the first reference) on the sidewalk shows her "
                "phone to Dona Cida (the old lady from the second reference) at her window, who smiles with one side of her mouth. "
                "No readable text.",
 "meta-valeria-noite": "Night at the small iron gate of a simple house, one yellow lamp. Valeria (the woman from the first reference) "
                       "stands outside with arms crossed, eyes red as if she had cried, serious; Tiao (the man from the second reference, "
                       "t-shirt) opens the gate, surprised. No car in the street. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Quase Ninguém no Brasil Chega aos R$ 100 Mil Guardados (Quem Faz Isso, Chega)"
MODELO = {"id": "g2jjQhlPaqY", "canal": "@conversacombarsi", "vezes": 26.4}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "QUASE NINGUÉM CHEGA AOS 100 MIL"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("QUASE NINGUÉM CHEGA AOS 100 MIL", "100 MIL", "verde"), "B": ("SALÁRIO MÍNIMO E R$ 103 MIL", "R$ 103 MIL", "verde"),
               "C": ("QUEM FAZ ISSO, CHEGA", "CHEGA", "amarelo")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Costureira aposentada|com *SALÁRIO MÍNIMO*|tem guardados|*R$ 103 MIL*!"
REELS_EMOJI = "1f62e"
PUBLICA = "2026-12-29 10:00"
PUBLICA_TXT = "terça, 29/12, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "domingo, 27/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-27T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a pessoa idosa a ESQUERDA, de perto, com o dedo nos labios pedindo segredo,
# fundo escuro com brilho quente atras; o texto grande a DIREITA, com «100 MIL» em verde).
CAPA = (_C, "Flat 2D cartoon on a dark background with a warm orange glow behind. LEFT half, close-up: Dona Cida (the old lady from the "
            "reference) looking straight at the viewer, serious and wise, an index finger on her lips as if keeping a secret. Leave the "
            "RIGHT half empty (dark) for the title text.", "segredo-cida")
CAPAS_TESTE = [
    (_JC, "Warm light in an old kitchen with a red checkered tablecloth: Dona Cida (the old lady from the second reference) turns her "
          "phone to Jessica (the young woman from the first reference), who covers her mouth, amazed. Leave the top third empty for the "
          "title text.", "tela-cozinha"),
    ("nenhuma", "MONEY mood, green and gold: a simple staircase of five steps drawn like a cartoon, tiny coins on the lowest step and a "
                "big pile of banknotes on the top step, glowing. Leave the top third empty for the title text.", "escada"),
]
DESC = ("Domingo à tarde, na cozinha da Dona Cida: costureira aposentada, um salário mínimo, e R$ 103.400 guardados em dois bancos. "
        "Quase ninguém no Brasil chega aos cem mil. Ela chegou.\n\n"
        "Neste Tião Conversa: a escada do dinheiro guardado no Brasil com os números do Raio X do Investidor Brasileiro (Anbima e "
        "Datafolha, 2025: 31% sem nada guardado; dos que têm reserva, 43% gastariam tudo em até seis meses; 36% com dinheiro aplicado) "
        "e do Fundo Garantidor de Créditos; por que cem mil é uma fronteira; as três perguntas que mostram onde você está; o que a Dona "
        "Cida fez por trinta anos e a promessa de 5% ao mês que ela recusou. Conteúdo educativo, não é recomendação de investimento.")
TAGS = ["100 mil guardados", "como juntar 100 mil", "reserva de emergência", "quanto o brasileiro tem guardado", "Raio X do Investidor",
        "guardar dinheiro ganhando pouco", "salário mínimo", "golpe da pirâmide", "educação financeira", "Tião Conversa", "Tião Poupador"]
PERGUNTA = "Quantos meses o seu guardado paga hoje, se a renda parasse amanhã? Só o número."
GIF = "foto"
PLAYLIST = "tiao-conversa"
