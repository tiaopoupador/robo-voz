# Cenas do video 12 MODELADO (longo com imagens: Por Que Quem Ganha Menos Chega ao Natal Com Mais Dinheiro Que Voce).
# Roteiro: roteiros/12-quem-ganha-menos-no-natal.md. 10/12/2026: modelo Dinheiro Descomplicado «Por Que Pessoas Com Menos Dinheiro
# Sempre Tem Mais Que Voce», 645 mil (ficha 12-preparo.md).
# As cenas com gente saem da Manus, com as fichas dos personagens; os fundos sem gente, da Cloudflare gratis ("cf").
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v11.cenas import IMG as _I11

IMG = {k: _I9[k] for k in ("portaria", "mercadinho", "rua-tiao")}
IMG.update({k: _I11[k] for k in ("mercadinho-natal", "guincho", "rua-suv")})
IMG["esteira-cabide"] = ("cf", "", "Close view of a modern living room corner: an expensive black home treadmill against a beige wall, used as "
                         "a clothes hanger, three blouses and a jacket hanging on its handles, a little dust on the belt." + VAZIO)
IMG["panela-venda"] = ("cf", "", "A simple Brazilian kitchen counter with an electric rice cooker and, next to it, a wooden rocking chair with "
                       "clothes piled on it, morning light from a small window, ready to be photographed for selling." + VAZIO)
IMG["rabanada-varanda"] = ("cf", "", "Night, the small simple porch of a modest Brazilian house with a warm yellow light: on a plastic chair, "
                           "a plate of Brazilian rabanada (fried sweet bread with cinnamon sugar) wrapped in aluminum foil, and on top a "
                           "small piece of cardboard with a scribble that is NOT readable. Christmas lights on the house next door." + VAZIO)
IMG["hospital-quadro"] = ("cf", "", "A hospital nurses' station at night: a whiteboard with a shift schedule grid drawn with markers (lines and "
                          "boxes only, NO readable words), a small Christmas garland on the top of the board, a coffee mug on the counter." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_VS = "valeria-ficha-a.jpg"
_PA = "patricia-ficha.jpg"
_PT = "patricia-ficha.jpg + tiao-ficha-oficial.jpg"
_PV = "patricia-ficha.jpg + valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_J = "jessica-ficha.jpg"
_JT = "jessica-ficha.jpg + tiao-ficha-oficial.jpg + valeria-ficha-a.jpg"
_L = "lourival-ficha.jpg + tiao-ficha-oficial.jpg"
# gente sem ficha: descrita sempre igual, para sair a mesma em todas as imagens
DAVI = ("Davi, Patricia's son: a Brazilian boy of 8 with brown skin, short curly black hair, a red t-shirt and shorts")
HENRIQUE = ("Henrique, a rich resident: Brazilian man about 55, white skin, grey slicked-back hair, a wrinkled dark grey suit with the tie "
            "loose, pale and worried face, a smartphone squeezed in his hand")
CASA_V = "the modern beige two-story house of Valeria with coconut palms (the attached street reference)"
IMG.update({
 "meta-lousa":          ("meta", _L, "cf:mercadinho-natal"),
 "meta-patricia-sai":   ("meta", _PA, "cf:rua-tiao"),
 "meta-tv-caminhao":    ("meta", _V + " + rua-casa-suv.jpg", "cf:rua-tiao"),
 "meta-sala-valeria":   ("meta", _V, "cf:esteira-cabide"),
 "meta-patricia-sala":  ("meta", _PT, "cf:rua-tiao"),
 "meta-churrasco":      ("meta", "valeria-ficha-a.jpg + patricia-ficha.jpg", "cf:rua-tiao"),
 "meta-loja-brinquedo": ("meta", _PA, "cf:rua-tiao"),
 "meta-jessica-celular": ("meta", _J, "cf:rua-tiao"),
 "meta-valeria-foto":   ("meta", _VS + " + rua-casa-suv.jpg", "cf:rua-tiao"),
 "meta-meio-fio":       ("meta", _JT, "cf:rua-tiao"),
 "meta-valeria-pasta":  ("meta", _V, "cf:rua-tiao"),
 "meta-cozinha-tres":   ("meta", _PV, "cf:rua-tiao"),
 "meta-plantao":        ("meta", _PA, "cf:hospital-quadro"),
 "meta-henrique":       ("meta", _T, "cf:portaria"),
})
PEDIDO = {
 "meta-lousa": "Morning inside a small simple Brazilian neighborhood grocery store in December, paper Christmas decorations. Behind the wooden "
               "counter, Seu Lourival (the man from the reference) taps with his finger a small BLACKBOARD on the wall with chalk scribbles "
               "(NOT readable), looking at the customer with a meaningful face. In front of the counter, Tiao (the man from the reference, "
               "mustard polo) holds a bag of bread rolls, surprised. No readable text.",
 "meta-patricia-sai": f"Early morning on a colorful Brazilian residential street. Patricia (the woman from the reference) in a white nurse "
                      f"uniform locks the gate of a small simple colorful one-story house, calm and smiling, while {DAVI} waits with a school "
                      "backpack and a blue bicycle. No readable text.",
 "meta-tv-caminhao": f"Night in December, in front of {CASA_V}, covered in Christmas blinking lights. A delivery truck with an open back. "
                     "Valeria (the woman from the reference) points excitedly while Tiao (the man from the reference, mustard polo) carries, "
                     "with effort, a HUGE flat TV box (75 inches) out of the truck. No car parked in front of the house. No logos, no readable text.",
 "meta-sala-valeria": "Inside a modern living room at night: a GIANT new flat TV on the wall, unopened appliance boxes piled in a corner (an air "
                      "fryer box, a coffee machine box), a shiny espresso machine on a sideboard, a black treadmill against the wall with "
                      "blouses hanging on it. Valeria (the woman from the reference) laughs holding the remote; Tiao (the man from the "
                      "reference, mustard polo) stands holding an empty cardboard box, looking around amazed. No readable text.",
 "meta-patricia-sala": f"Inside a small simple living room, warm light, December night: a simple sofa, a medium TV, a SMALL Christmas tree "
                       f"by the window, and under it one gift only, a used bicycle freshly painted BLUE with a red ribbon. {DAVI} looks at "
                       "the bicycle with shining eyes. In the doorway of the kitchen, Patricia (the woman from the reference) offers a cup of "
                       "coffee to Tiao (the man from the reference, mustard polo), who holds a small wrench. No readable text.",
 "meta-churrasco": "A Sunday barbecue on a colorful Brazilian residential street, a grill with smoke, plastic tables. Valeria (the woman in the "
                   "first reference) in a new elegant dress and big sunglasses, posing, while two neighbors admire her. A few meters away, "
                   "Patricia (the woman in the second reference) in simple flip-flops and a t-shirt, relaxed, laughing, eating. No text.",
 "meta-loja-brinquedo": f"Inside a toy store in December: in a glass showcase a big expensive video game console with a price tag (numbers NOT "
                        f"readable). Patricia (the woman from the reference) holds the hand of {DAVI}; both pass by the showcase smiling, "
                        "Davi pushing his blue bicycle. No logos, no readable text.",
 "meta-jessica-celular": "Afternoon on a colorful Brazilian residential sidewalk. Jessica (the young woman from the reference) proudly shows a "
                         "shiny brand-new smartphone to two girlfriends; in her other hand, her OLD phone, intact and working. The friends "
                         "are impressed. No logos, no readable text.",
 "meta-valeria-foto": f"Early morning on the porch of {CASA_V}. Valeria (the woman from the reference), dressed for work, looks at her phone "
                      "(screen glowing, no readable text), her face red with shame, one hand covering her mouth. No car in front of the house.",
 "meta-meio-fio": "Late afternoon, a colorful Brazilian residential street. Tiao (the man from the reference, mustard polo) and Jessica (the "
                  "young woman from the reference) sit side by side on the curb; she looks at her new phone, serious, ashamed. Across the "
                  "street, in the background, Valeria (the woman from the reference) walks home from the bus stop with her head down. No text.",
 "meta-valeria-pasta": "Night, the small simple porch of Tiao's house with a warm yellow light. Valeria (the woman from the reference) stands "
                       "holding an open BLUE paper folder and shows a stamped paper (stamp shape, NO readable words) to Tiao (the man from "
                       "the reference, mustard polo), who sits on a plastic chair, surprised. Then she smiles, tired. No readable text.",
 "meta-cozinha-tres": "Night, a small simple kitchen with warm light. Patricia (the woman from the first reference) and Valeria (the woman "
                      "from the second reference) sit at the kitchen table leaning over Patricia's phone (screen glowing, no readable text); "
                      "Patricia explains with her hands, Valeria listens carefully. Standing by the stove, Tiao (the man from the third "
                      "reference, mustard polo) holds a coffee pot. No readable text.",
 "meta-plantao": "Night at a hospital nurses' station with a small Christmas garland. Patricia (the woman from the reference) in a white nurse "
                 "uniform stands at a whiteboard with a shift schedule grid (NO readable words) and crosses one box with a marker, calm and "
                 "decided. No readable text.",
 "meta-henrique": f"6 a.m., the elegant lobby of an apartment building with a marble floor and a golden elevator door just opening. {HENRIQUE}, "
                  "steps out of the elevator. Behind the reception counter, Tiao (the man from the reference, mustard polo) looks at him; "
                  "a small old radio on the counter. Cold early-morning light. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Por Que Quem Ganha Menos Chega ao Natal Com Mais Dinheiro Que Você"
MODELO = {"id": "lB8tO-vo3bU", "canal": "@dinheirodescomplicadooficial", "vezes": None}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "NATAL COM DINHEIRO"
CAPA_LETRAS = {"A": ("NATAL COM DINHEIRO", "COM DINHEIRO", "amarelo"), "B": ("GANHA MENOS, TEM MAIS", "TEM MAIS", "verde"),
               "C": ("O 13º SUMIU?", "SUMIU?", "vermelho"), "D": ("PARECE RICA, ESTÁ NO FIADO", "FIADO", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Ganha *R$ 8.700*...|e foi a 1ª da lousa|do *FIADO*|3 dias depois do 13º!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-20 17:00"
PUBLICA_TXT = "domingo, 20/12, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "sexta, 18/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-18T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a sala partida ao meio: a esquerda cheia de coisas e a pessoa com a mao na
# cabeca; a direita limpa e a pessoa tranquila; o personagem do canal no meio, apontando os dois lados).
CAPA = (_V + " + patricia-ficha.jpg", "Flat 2D cartoon, a living room SPLIT in the middle at Christmas. LEFT half, warm and messy: a giant TV, "
        "piles of shopping bags and gift boxes, a treadmill with clothes hanging, Valeria (the woman from the reference) sitting on the sofa "
        "with her head in her hands. RIGHT half, clean and calm: a small Christmas tree, one blue bicycle with a red ribbon, Patricia (the "
        "nurse from the reference) relaxed on a simple sofa, smiling. In the CENTER, big, Tiao (mustard polo) pointing to both sides with "
        "both hands, a small knowing smile. Leave the TOP area empty for the title text.", "sala-partida")
CAPAS_TESTE = [
    (_L, "TENSION mood, red and dark green. Close-up of a small grocery store blackboard with chalk (the scribbles NOT readable) and "
         "Christmas decorations; Seu Lourival (the man from the reference) taps the blackboard with his finger; in the foreground, Tiao "
         "(mustard polo) looks shocked. Leave the top third empty for the title text.", "lousa-fiado"),
    (_T, "MONEY mood, green and gold. Tiao (mustard polo) smiling, holding a small green piggy bank wearing a tiny Santa hat; behind him a "
         "big red Christmas calendar page with a coin falling into a jar. Leave the top third empty for the title text.", "cofre-natal"),
    (_V, "SPLIT image. LEFT, cold blue: Valeria (the woman from the reference) at night looking at a long receipt that unrolls to the "
         "floor, worried. RIGHT, warm golden: a simple Christmas table with a small roast chicken and a panettone, a calm family laughing. "
         "Leave the top third empty for the title text.", "dois-natais"),
]
DESC = ("Três dias depois de o décimo terceiro cair na conta da rua inteira, o primeiro nome na lousa do fiado do mercadinho era o de "
        "quem mais ganha na rua: a Valéria, R$ 8.700 por mês. Duas casas depois, a Patrícia, enfermeira que ganha R$ 4.100, já tinha o "
        "Natal pago desde outubro.\n\n"
        "Neste vídeo o Tião conta por que o décimo terceiro some tão rápido (a contabilidade mental, do Nobel Richard Thaler), o que a Lei "
        "4.749 diz sobre as datas de pagamento, por que tudo o que você compra custa duas vezes, e o jeito da Patrícia em seis cenas: "
        "quantas vezes você vai usar, «se sumisse eu comprava de novo?», nunca trocar o que funciona, difícil gastar e fácil guardar, "
        "o Natal de seiscentos reais decidido antes, e o poder de dizer não. E o que a Valéria fez com o décimo terceiro, que ninguém na "
        "rua sabia.")
TAGS = ["décimo terceiro", "13º salário", "como guardar dinheiro no Natal", "por que quem ganha menos tem mais", "margem financeira",
        "custo por uso", "endividamento das famílias", "fiado", "educação financeira", "Tião Poupador"]
PERGUNTA = "O seu décimo terceiro deste ano é dinheiro de Natal ou dinheiro de janeiro?"
GIF = "foto"
