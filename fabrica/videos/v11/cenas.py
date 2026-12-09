# Cenas do video 11 MODELADO (longo so motion: O Marcos Ganhou uma SUV na Festa da Firma. O Porteiro Tinha R$ 44 Mil Guardados).
# Roteiro: roteiros/11-a-suv-da-festa.md. 09/12/2026: modelo POV Investimento, 207x (ficha 11-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com gente de verdade (o Tiao com 18 e com 25
# anos, o palco da festa, a desculpa da Valeria) e as 3 capas saem da Manus, com as fichas dos personagens.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO

IMG = {k: _I9[k] for k in ("portaria", "mercadinho", "balcao", "churrasco-flashback", "oficina", "rua-tiao", "casa-amarela")}
IMG["salao-festa"] = ("cf", "", "A rented party hall at night in a Brazilian town: colorful party lights, round tables with white tablecloths and "
                      "plates, a small improvised stage with a microphone stand and a banner with NO words, balloons." + VAZIO)
IMG["rua-suv"] = ("cf", "", "A colorful Brazilian residential street on a sunny Sunday morning: a two-story YELLOW house with a garage; in the "
                  "open garage a shiny black double-cab pickup truck, and in front of the house a brand-new BLACK SUV with a big RED BOW "
                  "on the hood. Small one-story colorful houses on the left." + VAZIO)
IMG["concessionaria"] = ("cf", "", "Inside a bright car dealership showroom: a shiny small RED hatchback car in the center on a polished white "
                         "floor, big glass windows, a desk with two chairs on the side, no logos." + VAZIO)
IMG["cozinha-amarela"] = ("cf", "", "A modern Brazilian kitchen at night with warm light: a table with two chairs, a smartphone lying on the "
                          "table with its screen glowing, a fruit bowl, a window to the dark street." + VAZIO)
IMG["varanda-valeria"] = ("cf", "", "The front porch of a modern beige two-story house at night in a Brazilian street, coconut palms, three "
                          "steps, a warm yellow porch light, an empty garage (no car)." + VAZIO)
IMG["rua-2020"] = ("cf", "", "A colorful Brazilian residential street in 2020, cloudy afternoon, completely empty, a discarded face mask on "
                   "the sidewalk, closed gates." + VAZIO)
IMG["guincho"] = ("cf", "", "A colorful Brazilian residential street on a Saturday morning: a flatbed tow truck carrying a brand-new black SUV "
                  "away, a folded red bow visible through the SUV back window, in front of a yellow two-story house." + VAZIO)
IMG["mercadinho-natal"] = ("cf", "", "Inside a small simple Brazilian neighborhood grocery store in December: Christmas decorations, a small "
                           "plastic Christmas tree on the wooden counter, and behind the counter a small BLACKBOARD on the wall with "
                           "chalk scribbles that are NOT readable." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_MS = "marcos-neutro.jpg + marcos-referencia.jpg + sandra-neutra.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg + cida-ficha.jpg"
JOVEM = ("Tiao at 18 years old: a YOUNG ADULT MAN with fully ADULT body proportions and an ADULT face (strong jaw, adult nose, "
         "a light shadow of beard on the chin and upper lip), the same face as the reference only slimmer; NEVER a boy, NEVER a child, "
         "NEVER a kid face. Short messy black hair, plain grey t-shirt, jeans, a black backpack")
IMG.update({
 "meta-tiao-chega":   ("meta", _T, "cf:rua-tiao"),
 "meta-tiao-25-carro": ("meta", _T, "cf:concessionaria"),
 "meta-marcos-palco": ("meta", _MS, "cf:salao-festa"),
 "meta-valeria-desculpa": ("meta", _V, "cf:rua-tiao"),
})
PEDIDO = {
 "meta-tiao-chega": f"Twelve years ago, warm nostalgic light: a colorful Brazilian residential street. {JOVEM}, arrives carrying a cardboard "
                    "box, looking at a small simple one-story house for rent. Behind, a yellow two-story house with a shiny silver car in "
                    "the garage. No readable text.",
 "meta-tiao-25-carro": "A bright car dealership showroom. Tiao at 25 (an ADULT man, the same face as the reference, short messy black hair, "
                       "thin mustache, mustard polo shirt) sits inside a shiny brand-new small RED hatchback, both hands on the steering "
                       "wheel, thoughtful and serious, looking at a sheet of paper on the dashboard. A car salesman in a white shirt smiles "
                       "outside the open door. No logos, no readable text.",
 "meta-marcos-palco": "Night, a rented party hall with colorful lights. On a small stage, Marcos (the tall slim man from the reference, "
                      "white shirt) raises a car key high, laughing, arms open. In front of the stage, Sandra (the woman from the reference) "
                      "stands on a chair filming with her phone, screaming with joy. Party guests blurred around. No readable text.",
 "meta-valeria-desculpa": "Morning, a colorful Brazilian residential street. Valeria (the woman from the reference) stands at the foot of the "
                          "small porch of Tiao's simple house, hands together, speaking loudly and sincerely, a little ashamed. Tiao (the "
                          "man from the reference, mustard polo) stands on the porch, surprised, holding a white chipped mug. In the "
                          "background, neighbors on the sidewalk watch; Dona Cida (the old lady from the reference) at a window. No text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "O Marcos Ganhou uma SUV na Festa da Firma. O Porteiro Tinha R$ 44 Mil Guardados"
MODELO = {"id": "66R2KIhOme4", "canal": "@povinvestimento", "vezes": 207}
RITMO = 1.0
VOZ_RITMO = 1.15
CAPA_TEXTO = "O PRÊMIO VEIO COM BOLETO"
CAPA_LETRAS = {"A": ("O PRÊMIO VEIO COM BOLETO", "BOLETO", "vermelho"), "B": ("SUV DE GRAÇA?", "DE GRAÇA?", "amarelo"),
               "C": ("R$ 44 MIL VENCEU", "R$ 44 MIL", "verde"), "D": ("GANHOU E FICOU MAIS POBRE", "MAIS POBRE", "vermelho")}
VINHETA = 3
REELS_DE = 0
REELS_TOPO = "Ganhou uma *SUV*|no sorteio da firma...|e o prêmio veio|com *BOLETO*!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-19 17:00"
PUBLICA_TXT = "sábado, 19/12, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "quinta, 17/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-17T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o colega no centro, rindo, girando a chave do SUV preto com laco; o heroi
# afastado, encostado, calmo, com o carro velho ao fundo).
CAPA = (_MS + " + " + _T, "Flat 2D cartoon, sunny Brazilian street. CENTER-RIGHT, big: Marcos (tall slim man, white shirt) laughing, spinning a "
        "car key on his finger, in front of a brand-new BLACK SUV with a huge RED BOW on the hood. FAR LEFT, smaller and calm: Tiao "
        "(short chubby man, mustard polo, thin mustache) leaning on a small old white 2001 sedan with rust spots, holding a white chipped "
        "mug, half smile. Leave the TOP area empty (sky) for the title text.", "suv-e-carro-velho")
CAPAS_TESTE = [
    (_MS, "TENSION mood, red and dark blue. Close-up: Marcos (tall slim man) holding a long paper bill that unrolls to the floor, his face "
          "shocked; behind him the black SUV with the red bow slowly coming undone. Leave the top third empty for the title text.", "boleto"),
    (_T, "MONEY mood, green and yellow. Tiao (short chubby man, mustard polo) on the LEFT smiling calmly with a green piggy bank; on the "
         "RIGHT, far away, a black SUV with a red bow on a tow truck leaving. Leave the top third empty for the title text.", "cofrinho-e-guincho"),
    (_MS, "SPLIT image. LEFT, golden party light: Marcos on a stage raising a car key, confetti. RIGHT, cold blue night: Marcos alone in a "
          "kitchen, hand on his forehead, looking at a phone with red numbers. Leave the top third empty for the title text.", "palco-e-cozinha"),
]
DESC = ("O Marcos ganhou uma SUV zero de R$ 230 mil no sorteio da festa da firma. Na segunda, às sete da manhã, ele estava na portaria do "
        "Tião com o termo de entrega na mão: IPVA, emplacamento, transferência e seguro por conta do ganhador.\n\n"
        "Neste vídeo o Tião faz a conta do prêmio no balcão: o IPVA de 4% (em São Paulo, Lei estadual 13.296; cada estado tem a sua lei), o "
        "seguro, o combustível e a manutenção, uns R$ 2.417 por mês só para a SUV existir. E as duas saídas: vender a SUV e quitar a picape "
        "com o desconto dos juros que o Código de Defesa do Consumidor garante (artigo 52, § 2º). Mais: o que o Tião respondeu sobre os "
        "seus R$ 44 mil, juntados em 12 anos, e a desculpa da Valéria, em voz alta.")
TAGS = ["ganhou um carro", "prêmio de sorteio", "IPVA", "quanto custa manter um carro", "SUV", "quitar financiamento antes",
        "desconto de juros na quitação", "carro financiado", "educação financeira", "Tião Poupador"]
PERGUNTA = "Se fosse você, ficava com a SUV ou fazia a conta do Marcos?"
GIF = "foto"
