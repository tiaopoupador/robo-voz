# Cenas do video 10 MODELADO (Tiao Conversa: Como o Banco Te Trata em Cada Saldo da Sua Conta). Roteiro: roteiros/10-o-banco-em-cada-saldo.md.
# 09/12/2026: modelo Dark Ledger «How Banks Treat You at Every Level of Wealth», 1,42 milhao (ficha 10-preparo.md).
# 1.o video com as imagens feitas pela Manus (fabrica/manus_imagens.py), com as fichas dos personagens anexadas.
# Parte 1 (escrita antes da voz): capas, pedidos de imagem e textos do YouTube. A parte 2 (a montagem fala a fala, L) entra
# depois da voz, com os tempos de cada palavra.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3

RUA = "fundo-banquinho"
_T = "tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_MS = "marcos-neutro.jpg + marcos-referencia.jpg + sandra-neutra.jpg + tiao-ficha-oficial.jpg + rua-das-duas-casas.jpg"
# o gerente e gente nova (sem ficha): descrito sempre igual, para sair o mesmo nas 3 imagens
FABRICIO = ("Fabricio, the bank manager: Brazilian man about 40, light brown skin, short neat black hair with a side part, clean-shaven, "
            "navy-blue suit, white shirt, thin dark-red tie, a lanyard with a plain white badge (no text)")
# 09/12: a 1.a leva deu o Tiao de 18 com cara de menino de 12 (regra do canal: nunca cara de crianca). Agora: corpo e rosto de adulto.
JOVEM = ("Tiao at 18 years old: a YOUNG ADULT MAN with fully ADULT body proportions and an ADULT face (strong jaw, adult nose, "
         "a light shadow of beard on the chin and upper lip, as tall as the adults around him), the same face as the reference only slimmer; "
         "NEVER a boy, NEVER a child, NEVER a kid face, NEVER big childish eyes. Short messy black hair, plain grey t-shirt, jeans, a black backpack")
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG.update({
 "meta-caixa-18":      ("meta", _T, ""),
 "meta-fila-18":       ("meta", _T, ""),
 "meta-balcao-caixa":  ("meta", _T, ""),
 "meta-envelope":      ("meta", "nenhuma", ""),
 "meta-onibus":        ("meta", _T, ""),
 "meta-porta-giratoria": ("meta", _T, ""),
 "meta-sala-gerente":  ("meta", _T, ""),
 "meta-monitor":       ("meta", _T, ""),
 "meta-valeria-pasta": ("meta", _V, ""),
 "meta-cobertura":     ("meta", _T, ""),
 "meta-suv-laco":      ("meta", _MS, ""),
})
PEDIDO = {
 "meta-caixa-18": f"Night, a simple old ATM booth of a Brazilian bank branch in a modest street, fluorescent light. {JOVEM}, stands at the ATM, "
                  "smiling surprised at the screen (the screen glows, no readable text). Nobody else.",
 "meta-fila-18": f"Inside an old crowded Brazilian bank branch hall, a long queue between grey stanchion ropes. {JOVEM}, is the LAST person in the "
                 "queue, tired, looking at a wall clock. The other people in the queue are seen from behind, blurred, small. No readable text.",
 "meta-balcao-caixa": f"A bank teller counter behind glass. A female bank teller (about 35, hair in a bun, bank uniform) stamps a paper without "
                      f"looking up, bored. In front of the glass: {JOVEM.replace('18 years old', '19 years old')}, holding a small deposit envelope, waiting. No readable text.",
 "meta-envelope": "Close-up of a small metal mailbox on the low wall of a simple colorful Brazilian house, with a shiny GOLDEN envelope sticking out "
                  "of it, catching the morning sun. The envelope has no readable text and no bank logo.",
 "meta-onibus": "Inside a city bus in the morning, Tiao (adult man about 30, mustard polo shirt) sitting by the window, looking at his phone with a "
                "small smile and raised eyebrows (the phone screen glows, no readable text). Other passengers blurred in the background.",
 "meta-porta-giratoria": "Morning, the entrance of a modern Brazilian bank branch: a big revolving glass door with a steel frame. Tiao (adult man "
                         "about 30, mustard polo shirt, a short yellow pencil in the pocket) pushes the revolving door, entering, a bit shy. "
                         "No logos, no readable text.",
 "meta-sala-gerente": f"A bank manager's office with air conditioning, a framed landscape picture on the wall, a wooden desk with a brown leather "
                      f"folder. {FABRICIO}, sits behind the desk smiling. Tiao (adult man about 30, mustard polo shirt) sits on the EDGE of the "
                      "chair, holding a small white PORCELAIN coffee cup with a saucer carefully with BOTH hands, afraid to break it. No readable text.",
 "meta-monitor": f"Same bank manager's office. {FABRICIO}, turns his computer monitor toward Tiao (adult man about 30, mustard polo shirt). "
                 "The monitor shows a simple green line chart going slowly up (no numbers, no text). Tiao looks at the screen, surprised.",
 "meta-valeria-pasta": "A Brazilian bank branch hall, a desk near the door with a small sign shape (no readable text). Valeria (the woman from the "
                       "reference) sits at the desk, looks down, ashamed, hiding a BLUE paper folder behind her handbag. In the background, "
                       "slightly blurred, Tiao (adult man about 30, mustard polo shirt) walks toward the door. No readable text.",
 "meta-cobertura": "Night, the lobby of an elegant apartment building with marble floor and a golden elevator door. A distinguished older man "
                   "(about 60, grey suit, silver hair, a brown leather briefcase) waits for the elevator. Behind the reception desk, Tiao "
                   "(adult man about 30, mustard polo shirt) presses the elevator button for him. No readable text.",
 "meta-suv-laco": "Sunday morning on Tiao's street (the attached street reference: colorful one-story houses and the YELLOW two-story house of "
                  "Marcos with the black pickup). In front of the yellow house, next to the black pickup, a brand-new BLACK SUV with a big RED "
                  "BOW on the hood. Marcos (the tall slim man from the reference) opens his arms, laughing, shouting toward the camera; Sandra "
                  "(the woman from the reference) at the gate, crying with joy. No logos, no readable text, no license plate text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Como o Banco Te Trata em Cada Saldo da Sua Conta"
MODELO = {"id": "2LXED3ENhck", "canal": "@darkledger13", "vezes": None}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "ME CHAMOU DE SEU TIÃO"
CAPA_LETRAS = {"A": ("ME CHAMOU DE SEU TIÃO", "SEU TIÃO", "amarelo"), "B": ("MESMO BANCO, OUTRA CARA", "OUTRA CARA", "amarelo"),
               "C": ("O BANCO TE MEDE", "TE MEDE", "vermelho"), "D": ("NO VERMELHO NINGUÉM TE VÊ", "VERMELHO", "vermelho")}
VINHETA = 3  # a vinheta entra depois da fala 3 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Doze anos de fila...|e um dia o gerente|me serviu *CAFÉ*|na porcelana!"
REELS_EMOJI = "1f62e"
PUBLICA = "2026-12-18 10:00"
PUBLICA_TXT = "sexta, 18/12, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "quarta, 16/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-16T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o cliente na poltrona de couro no escritorio do banco, os gerentes de terno
# em volta servindo cafe e trazendo papeis; a janela com a cidade).
CAPA = (_T, "Flat 2D cartoon, a bank manager's office with wood panels and a big window with the city skyline. In the CENTER-LEFT, Tiao sits "
            "in a brown leather armchair, a bit uncomfortable, in his mustard polo shirt. Around him, THREE bank employees in navy suits bow and "
            "serve him: one offers coffee in a white porcelain cup and saucer, one puts a stack of papers on the desk, one holds a leather "
            "folder. Leave the TOP RIGHT area empty (wall) for the title text.", "sala-cafe")
CAPAS_TESTE = [
    (_T, "SPLIT image with a thick white line in the middle. LEFT half, cold grey-blue: young Tiao (18, slimmer, grey t-shirt, backpack) at the "
         "end of a long bank queue, looking at the clock, a big RED minus sign floating above him. RIGHT half, warm golden: Tiao today (mustard "
         "polo, thin mustache) holding a porcelain coffee cup, a man in a navy suit smiling and opening a door for him. Leave the top third empty "
         "for the title text.", "fila-e-cafe"),
    (_T, "TENSION mood, dark blue and red. A giant staircase made of huge coins, each step taller; Tiao (mustard polo) climbs it; at the bottom "
         "step a red overdraft warning light; at the top a door with golden light and a man in a suit waiting. Leave the top third empty for "
         "the title text.", "escada-de-moedas"),
    (_T, "Close portrait: Tiao in a bank queue under a RED light, looking at his phone with worry, a small RED minus sign glowing on the phone. "
         "Behind him, out of focus, a bank employee walks past without looking. Leave the top third empty for the title text.", "vermelho"),
]
DESC = ("Doze anos de conta no mesmo banco. Aos 18, o Tião ficou uma hora e quarenta na fila para ouvir «não tem o que fazer». Hoje, com "
        "R$ 44 mil guardados, o gerente esperava por ele na porta da sala, com café na porcelana.\n\n"
        "Neste vídeo o Tião sobe a escada inteira, degrau por degrau: o vermelho (o limite que parece saldo e os juros do cheque especial, "
        "que a Resolução CMN 4.765 limita a 8% ao mês), os R$ 200 (os serviços essenciais que o banco não pode cobrar, Resolução 3.919, e o "
        "Pix de graça, Resolução BCB 19), os R$ 2 mil (o cartão pré-aprovado e o teto do rotativo da Lei 14.690), os R$ 15 mil (o cadastro "
        "positivo, Lei Complementar 166) e os R$ 44 mil (a sala do gerente e as três perguntas antes de assinar qualquer coisa). "
        "Os valores da escada são os da conta do Tião: cada banco escolhe as suas faixas e não publica.")
TAGS = ["como o banco te trata", "gerente do banco", "cheque especial", "juros do cheque especial", "serviços essenciais gratuitos",
        "tarifa bancária", "pix é de graça", "rotativo do cartão", "cadastro positivo", "cliente alta renda", "educação financeira",
        "Tião Poupador", "Tião Conversa"]
PERGUNTA = "Em que degrau o seu banco já te tratou diferente?"
GIF = "foto"
PLAYLIST = "tiao-conversa"
