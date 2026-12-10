# Cenas do video 14 MODELADO (longo so motion: Como a Familia Trata o Tiao no Natal Quando Descobre Que Ele Tem Dinheiro).
# Roteiro: roteiros/14-a-familia-no-natal.md. 10/12/2026: modelo Dark Ledger «How Your Own Family Treats You When You Become the
# First Millionaire», 118 mil views (ficha 14-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com a familia do Tiao (gente nova, descrita
# sempre igual) e as capas saem da Manus. O placar em cima de cada parente e as contas da picape sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v11.cenas import JOVEM

IMG = {k: _I9[k] for k in ("portaria", "rua-tiao")}
IMG["casa-tia"] = ("cf", "", "Christmas day in a simple house in a small Brazilian countryside town: a dirt street, a backyard with a big mango "
                   "tree, and under it a LONG improvised table made of two old wooden doors on trestles, covered with a flowered "
                   "tablecloth and plates of food, plastic chairs around it, a string of Christmas lights." + VAZIO)
IMG["rodoviaria"] = ("cf", "", "Night, a tiny bus station in a small Brazilian countryside town: one old bus with its door open, a concrete "
                     "bench, a yellow lamp, a ticket window with NO readable text." + VAZIO)
IMG["patio-usados"] = ("cf", "", "Morning, the open-air lot of a used car store on a small-town avenue in Brazil: a row of used cars and, in "
                       "front, a shiny SILVER double-cab pickup truck, colorful plastic flags on a string, a small office with a glass door, "
                       "NO readable signs." + VAZIO)
IMG["cozinha-formica"] = ("cf", "", "Night, a simple small Brazilian kitchen: an old YELLOW formica table with two chairs, two coffee cups, a "
                          "cloth coffee strainer on a stand, a gas stove, a calendar with NO readable text on the wall." + VAZIO)
IMG["quartinho"] = ("cf", "", "Morning, a tiny back room of a simple countryside house: a single bed with a crocheted bedspread, a black "
                    "backpack on a chair, a small window showing the neighbor kitchen a few meters away." + VAZIO)
IMG["corredor-ps"] = ("cf", "", "Night, the corridor of a small-town emergency room in Brazil: a shiny floor reflecting the white lights, a "
                      "row of plastic seats along the wall, a closed door with a small window, quiet and cold." + VAZIO)
IMG["casa-lurdes"] = ("cf", "", "Inside a simple seamstress's house in a small Brazilian town: in the corner, an old BLACK pedal sewing machine "
                      "with a white crocheted cloth on top, fabric rolls on a shelf, a window with lace curtains." + VAZIO)
IMG["loja-material"] = ("cf", "", "Saturday morning inside a busy Brazilian building materials store: bags of cement stacked to the ceiling, "
                        "piles of bricks, a long counter with a cash register and a card machine, a number display for the queue with NO "
                        "readable text." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_R = "rafa-ficha.jpg + tiao-ficha-oficial.jpg"
# gente sem ficha: descrita sempre igual, para sair a mesma em todas as imagens
NAIR = ("Dona Nair, Tiao's mother: Brazilian woman about 67, brown skin, short grey curly hair, small round glasses, a simple flowered "
        "dress, a yellow measuring tape around her neck")
TONINHO = ("Toninho, Tiao's older brother: Brazilian man about 42, brown skin, short black hair grey at the temples, a thick mustache, "
           "stocky, a grey mechanic work shirt with grease stains")
ZULEIDE = "aunt Zuleide: Brazilian woman about 64, plump, red-brown hair in a bun, a bright orange blouse, a dish towel on her shoulder"
ZE = "uncle Ze: Brazilian man about 66, thin, bald with white sideburns, a white short-sleeve button shirt"
DAMIAO = ("Seu Damiao, a bricklayer: Brazilian man about 58, dark brown skin, white stubble, a faded cap, a t-shirt with a hole on the "
          "shoulder, cement-stained work boots, a ring of keys hanging from his belt loop")
FABIANO = "Fabiano: Brazilian man about 40, light skin, neat short brown hair, a navy polo shirt, a smartwatch, an SUV key in his hand"
IMG.update({
 "meta-rafa-copo":     ("meta", _R, "cf:casa-tia"),
 "meta-tio-ze":        ("meta", _T, "cf:casa-tia"),
 "meta-rodoviaria":    ("meta", _T, "cf:rodoviaria"),
 "meta-toninho-picape": ("meta", _T, "cf:patio-usados"),
 "meta-cozinha-pedido": ("meta", _T, "cf:cozinha-formica"),
 "meta-mae-cafe":      ("meta", _T, "cf:quartinho"),
 "meta-almoco-garfo":  ("meta", _T, "cf:casa-tia"),
 "meta-gola":          ("meta", _T, "cf:casa-tia"),
 "meta-corredor":      ("meta", _T, "cf:corredor-ps"),
 "meta-mae-maca":      ("meta", _T, "cf:corredor-ps"),
 "meta-maquina-noite": ("meta", "nenhuma", "cf:casa-lurdes"),
 "meta-maquina-porta": ("meta", "nenhuma", "cf:casa-lurdes"),
 "meta-loja-gancho":   ("meta", "nenhuma", "cf:loja-material"),
})
PEDIDO = {
 "meta-rafa-copo": f"Christmas lunch under a mango tree in a simple countryside backyard in Brazil: a LONG table made of two old doors on "
                   f"trestles, full of food (roast turkey, rice, salad, a big dessert dish). Rafa (the young man from the first reference) "
                   f"STANDS in the middle of the table, glass raised and a fork tapping it, proudly pointing at Tiao (the man from the "
                   f"second reference, mustard polo). The whole family turns to Tiao, surprised: {ZULEIDE}, drops her fork; {NAIR}, looks "
                   f"down calmly. Tiao holds a dessert spoon in the air. No readable text.",
 "meta-tio-ze": f"Christmas afternoon at the long table under the mango tree. {ZE}, laughs loudly wiping his mouth with a napkin and points "
                "at Tiao (the man from the reference, mustard polo), who laughs politely. On the other side of the table, "
                f"{TONINHO}, does NOT laugh: serious, holding a glass still, staring at Tiao. No readable text.",
 "meta-rodoviaria": f"Night, twelve years ago, warm nostalgic faded light, a tiny countryside bus station. {JOVEM}. Next to him, a younger "
                    "Toninho (Brazilian man about 30, brown skin, short black hair, thick mustache, stocky, grey work shirt) pushes a "
                    "folded banknote into the pocket of young Tiao's jacket, laughing; young Tiao tries to refuse. An old bus with its door "
                    "open behind them. No readable text.",
 "meta-toninho-picape": f"Morning, the lot of a used car store on a small-town avenue. {TONINHO}, walks proudly around a shiny SILVER "
                        "double-cab pickup truck while a salesman in a white shirt slaps the hood. Toninho waves happily toward Tiao (the "
                        f"man from the reference, mustard polo), who stands on the sidewalk next to {NAIR}, holding a small bag of sewing "
                        "thread. No readable text.",
 "meta-cozinha-pedido": f"Night, a simple small kitchen with an old YELLOW formica table. {TONINHO}, sits across the table, nervous, "
                        "leaning forward, both hands open as if asking for something big. Tiao (the man from the reference, mustard polo) "
                        "listens seriously with his hands around a coffee cup. Two cups of coffee. No readable text.",
 "meta-mae-cafe": f"Morning, a tiny back room with a single bed. {NAIR}, sits on the edge of the bed laughing while telling a story, offering "
                  "a cup of coffee to Tiao (the man from the reference, mustard polo), who sits next to her with a sad face starting to "
                  "smile. Warm soft light. No readable text.",
 "meta-almoco-garfo": f"Sunday lunch at the long table under the mango tree, leftovers of Christmas on the plates, everyone uncomfortable. "
                      f"At the FAR end of the table, {TONINHO}, has just put his fork down and speaks quietly, sad and accusing, looking "
                      f"at Tiao (the man from the reference, mustard polo), at the other end. {ZULEIDE}, looks down at her plate; {ZE}, "
                      f"stirs the ice in his glass; only {NAIR}, looks at Tiao. No readable text.",
 "meta-gola": f"Late afternoon, a dirt backyard of a simple countryside house. Tiao (the man from the reference, mustard polo) stands with "
              f"his head down, a backpack on one shoulder; {NAIR}, stands in front of him and gently fixes the collar of his shirt with "
              "both hands, saying something short and tender. Golden light. No readable text.",
 "meta-corredor": f"Night, the corridor of a small-town emergency room, shiny floor, white cold lights. {TONINHO}, sits on a plastic seat "
                  "crying and laughing at the same time, holding a fifty reais banknote in his hand; Tiao (the man from the reference, "
                  "mustard polo) sits next to him with a hand on his shoulder. No readable text.",
 "meta-mae-maca": f"Night, a simple small-town emergency room bay with a curtain. {NAIR}, lies on a hospital bed, tired but awake, without "
                  "glasses, holding the hand of Tiao (the man from the reference, mustard polo), who sits on a stool next to the bed "
                  "listening with wet eyes. Soft light. No readable text.",
 "meta-maquina-noite": f"Night, many years ago, warm nostalgic faded light, a simple countryside living room. {NAIR} (younger, about 55, dark "
                       "curly hair), sews school uniforms on an old BLACK pedal sewing machine under a single hanging lamp, a pile of "
                       "folded white uniforms beside her. No readable text.",
 "meta-maquina-porta": "Early morning, the small simple front porch of a countryside house: an old BLACK pedal sewing machine, freshly "
                       "dusted, placed right in front of the closed wooden door, no note, no bow. A pair of old slippers by the door. "
                       "Soft morning light. No people. No readable text.",
 "meta-loja-gancho": f"Saturday morning, a busy building materials store, cement bags to the ceiling. At the counter, {FABIANO}, smiles "
                     f"awkwardly holding a second credit card toward the card machine. Right behind him, {DAMIAO}, hands a folded sheet "
                     "of paper to the clerk. Other customers in the queue. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Como a Família Trata o Tião no Natal Quando Descobre Que Ele Tem Dinheiro"
MODELO = {"id": "yg_Bl2lfCSA", "canal": "@darkledger13", "vezes": 0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "A FAMÍLIA MUDOU"
CAPA_LETRAS = {"A": ("A FAMÍLIA MUDOU", "MUDOU", "vermelho"), "B": ("R$ 44 MIL NA MESA DE NATAL", "R$ 44 MIL", "amarelo"),
               "C": ("ME PAGA QUANDO FICAR RICO", "FICAR RICO", "vermelho"), "D": ("QUEM NUNCA PEDIU NADA", "NUNCA PEDIU", "amarelo")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "O primo contou|na *CEIA DE NATAL*|quanto o Tião|tem *GUARDADO*!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-23 18:00"
PUBLICA_TXT = "quarta, 23/12, às 18h (Brasília, 21h em Lisboa)"
PRAZO = "segunda, 21/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-21T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o heroi no CENTRO, calmo, de frente; a ESQUERDA quem o apoia com a mao no
# ombro dele; a DIREITA o irmao de bracos cruzados, emburrado, com outra parente a mao no ombro do irmao; casas ao fundo).
CAPA = (_T, f"Flat 2D cartoon, a dirt street of a small Brazilian countryside town with simple houses and a mango tree. CENTER, big: Tiao "
            f"(mustard polo) standing calm, a small confident half smile, holding a white chipped mug. LEFT: {NAIR}, with one hand on "
            f"Tiao's shoulder, proud and calm. RIGHT: {TONINHO}, arms crossed, frowning with envy; next to him {ZULEIDE}, with a hand on "
            "Toninho's shoulder, judging Tiao with a frown. Leave the TOP area empty (sky) for the title text.", "familia-dividida")
CAPAS_TESTE = [
    (_R, f"TENSION mood, warm red light. A long Christmas table under a mango tree; Rafa (the young man from the first reference) stands "
         "tapping a glass with a fork; the WHOLE family turns at the same time toward Tiao (the man from the second reference, mustard "
         "polo), who freezes with a dessert spoon in the air. Leave the top third empty for the title text.", "garfo-no-copo"),
    (_T, f"Night, a simple kitchen with a yellow formica table. {TONINHO}, leans over the table pointing at Tiao (mustard polo), who holds a "
         "fifty reais banknote between two fingers, serious. Leave the top third empty for the title text.", "cinquenta-reais"),
    (_T, f"Soft emotional light. {NAIR}, sits at an old BLACK pedal sewing machine, smiling with wet eyes; Tiao (mustard polo) stands "
         "behind her with a hand on her shoulder. Leave the top third empty for the title text.", "maquina-de-costura"),
]
DESC = ("Dia 25, almoço de Natal na casa da tia, no interior. O primo Rafa bateu o garfo no copo e contou para a família inteira que o "
        "Tião, porteiro de R$ 2.800, tem R$ 44 mil guardados. Em três dias vieram o pedido disfarçado de brincadeira, os R$ 20 mil do "
        "irmão, o telefonema da tia e uma acusação na mesa.\n\n"
        "Neste vídeo: como a família trata quem tem dinheiro guardado, quem muda primeiro, como dizer não sem perder ninguém, a conta "
        "da picape usada (o custo efetivo total que a loja tem de mostrar antes de você assinar, Resolução CMN 4.881/2020), o que o "
        "Código Civil diz do empréstimo (arts. 586 e 591), o livro «A Psicologia Financeira», de Morgan Housel, e o segredo da mãe do "
        "Tião, a máquina de costura. Não é recomendação de investimento.")
TAGS = ["família e dinheiro", "emprestar dinheiro para família", "como dizer não", "dinheiro guardado", "reserva de emergência",
        "financiamento de carro", "custo efetivo total", "inveja na família", "Natal em família", "educação financeira",
        "Tião Poupador", "história de dinheiro"]
PERGUNTA = "Quem na sua família nunca te pediu nada? E como foi a primeira vez que você disse não?"
GIF = "foto"
