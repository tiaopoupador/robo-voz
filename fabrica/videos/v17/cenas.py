# Cenas do video 17 MODELADO (longo com imagens: O Que Acontece Se Voce Nunca Pagar o Cartao de Credito? (Passo a Passo)).
# Roteiro: roteiros/17-cartao-nunca-pagar.md. 10/12/2026: modelo Tuco Investe «O Que Acontece Se Voce Nunca Pagar o Seu Cartao de
# Credito? (Passo a Passo)», 171 mil views (ficha 17-preparo.md).
# As cenas com gente e as capas saem da Manus (com as fichas); os fundos vazios da Cloudflare gratis (IMG "cf").
# A linha do tempo da fatura (calendario que vira as folhas: dia 1, mes 1, mes 2, mes 3, 1 ano, 5 anos) e as contas sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v16.cenas import IMG as _I16

IMG = {k: _I9[k] for k in ("rua-tiao", "mercadinho")}
IMG["portao-tiao"] = _I16["portao-tiao"]
IMG["varanda-noite"] = ("cf", "", "10 p.m., the small porch of a simple one-story Brazilian house: a single yellow lamp, two plastic chairs, a "
                        "small iron gate, a white chipped mug on the floor next to a chair, the quiet street dark behind." + VAZIO)
IMG["quarto-jessica"] = ("cf", "", "Night, a small simple bedroom of a young woman in Brazil: a single bed with a lilac blanket, fairy lights on "
                         "the wall, a phone charger on the pillow, a drawer half open full of unopened letters." + VAZIO)
IMG["escritorio-dividas"] = ("cf", "", "A plain office room: shelves and a trolley stacked with grey cardboard boxes full of paper files, a "
                             "fluorescent light, NO readable text, nobody." + VAZIO)
IMG["cozinha-cida"] = ("cf", "", "Sunday afternoon, the old kitchen of an elderly Brazilian lady: a table with a red checkered tablecloth, a "
                       "thermos of coffee and three cups, a cuckoo clock on the wall, a window with lace curtains." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_J = "jessica-ficha.jpg"
_JT = "jessica-ficha.jpg + tiao-ficha-oficial.jpg"
_JV = "jessica-ficha.jpg + valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_JC = "jessica-ficha.jpg + cida-ficha.jpg + tiao-ficha-oficial.jpg"
LOURIVAL = "lourival-ficha.jpg"
OFICIAL = "a court officer: Brazilian man about 50, light brown skin, a simple grey suit, a folder under his arm, polite and neutral"
IMG.update({
 "meta-carta-portao":   ("meta", _JT, "cf:portao-tiao"),
 "meta-varanda-le":     ("meta", _JT, "cf:varanda-noite"),
 "meta-fatura-setembro":("meta", _J,  "cf:quarto-jessica"),
 "meta-onibus-ignora":  ("meta", _J,  "cf:rua-tiao"),
 "meta-recusado":       ("meta", "jessica-ficha.jpg + lourival-ficha.jpg", "cf:mercadinho"),
 "meta-gaveta":         ("meta", _J,  "cf:quarto-jessica"),
 "meta-ligacoes":       ("meta", _J,  "cf:rua-tiao"),
 "meta-valeria-chega":  ("meta", _JV, "cf:varanda-noite"),
 "meta-cartas-abertas": ("meta", _JT, "cf:varanda-noite"),
 "meta-empresa-msg":    ("meta", _J,  "cf:quarto-jessica"),
 "meta-citacao":        ("meta", "nenhuma", "cf:rua-tiao"),
 "meta-cinco-anos":     ("meta", _J,  "cf:rua-tiao"),
 "meta-semana-depois":  ("meta", _JT, "cf:portao-tiao"),
 "meta-apaga-app":      ("meta", _JT, "cf:portao-tiao"),
 "meta-cida-celular":   ("meta", _JC, "cf:cozinha-cida"),
})
PEDIDO = {
 "meta-carta-portao": "10 p.m. at the small iron gate of a simple house, a single yellow lamp. Jessica (the young woman from the first "
                      "reference) stands outside, scared, eyes red, holding three credit card bills and an opened letter with red lines "
                      "of text, stretching it toward Tiao (the man from the second reference, t-shirt and shorts), who opens the gate, "
                      "worried. No readable text.",
 "meta-varanda-le": "Night, a small porch lit by one yellow lamp. Jessica (the young woman from the first reference) sits on a plastic "
                    "chair hugging her knees; Tiao (the man from the second reference) reads a letter under the lamp, calm and serious, a "
                    "white chipped mug beside him. No readable text.",
 "meta-fatura-setembro": "FLASHBACK in slightly faded colors, night in a small bedroom. Jessica (the young woman from the reference) lies "
                         "on the bed looking at her glittery phone showing a banking app bill, then turning the screen down with a tired "
                         "face. No readable text.",
 "meta-onibus-ignora": "FLASHBACK in slightly faded colors, daytime inside a city bus. Jessica (the young woman from the reference) laughs "
                       "with a friend, her glittery phone buzzing with notifications that she ignores. No readable text.",
 "meta-recusado": "FLASHBACK in slightly faded colors, the counter of a small neighborhood grocery. Jessica (the young woman from the "
                  "first reference) stares embarrassed at a card machine showing a red screen; behind the counter, Seu Lourival (the man "
                  "from the second reference) looks at her with pity; two neighbors in the queue watch. No readable text.",
 "meta-gaveta": "FLASHBACK in slightly faded colors, a small bedroom. Jessica (the young woman from the reference) folds a letter without "
                "reading it and pushes it into a drawer already full of unopened letters. No readable text.",
 "meta-ligacoes": "FLASHBACK in slightly faded colors, a sidewalk at lunchtime. Jessica (the young woman from the reference) looks at her "
                  "ringing phone showing an unknown number and turns it face down, anxious. No readable text.",
 "meta-valeria-chega": "Night, a small porch lit by a yellow lamp. Valeria (the woman from the second reference) has just come through the "
                       "gate in slippers and sits next to Jessica (the young woman from the first reference), holding her hand, serious "
                       "and kind; Tiao (the man from the third reference) listens standing. No readable text.",
 "meta-cartas-abertas": "Night, a small porch. Jessica (the young woman from the first reference) has opened a pile of letters on a "
                        "plastic chair and adds numbers on her phone, shocked; Tiao (the man from the second reference) leans over to "
                        "look. No readable text.",
 "meta-empresa-msg": "A small bedroom. Jessica (the young woman from the reference) frowns at her phone showing a message from an unknown "
                     "company logo (a generic grey square, no letters). No readable text.",
 "meta-citacao": f"Daytime at the door of a simple Brazilian house: {OFICIAL}, hands a sheet of paper to a young woman whose face is NOT "
                 "visible (seen from behind, curly hair with a lilac scrunchie). Calm, not threatening. No readable text.",
 "meta-cinco-anos": "A small real estate office. Jessica (the young woman from the reference), looking about five years older, sits in "
                    "front of a broker who shakes his head looking at a computer screen. No readable text.",
 "meta-semana-depois": "Daytime at the small iron gate. Jessica (the young woman from the first reference), smiling for the first time, "
                       "shows her phone with a payment receipt to Tiao (the man from the second reference, mustard polo), who smiles. "
                       "No readable text.",
 "meta-apaga-app": "Daytime at the small iron gate. Jessica (the young woman from the first reference) deletes an app from her glittery "
                   "phone, determined; Tiao (the man from the second reference, mustard polo) watches with arms crossed and a half smile. "
                   "No readable text.",
 "meta-cida-celular": "Sunday afternoon in an old kitchen with a red checkered tablecloth. Dona Cida (the old lady from the second "
                      "reference) turns her phone screen toward Jessica (the young woman from the first reference), who covers her mouth "
                      "with her hand, amazed; Tiao (the man from the third reference) sits beside them with a coffee cup. The phone "
                      "screen is NOT visible to the viewer. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "O Que Acontece Se Você Nunca Pagar o Cartão de Crédito? (Passo a Passo)"
MODELO = {"id": "GdIt_tdFiXY", "canal": "@tucoinveste", "vezes": 0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "E SE NUNCA PAGAR?"
# 3 capas (Ed, 10/12: «gerar somente 3 que sao as que realmente vamos usar»)
CAPA_LETRAS = {"A": ("E SE NUNCA PAGAR?", "NUNCA PAGAR?", "amarelo"), "B": ("PODE DAR PRISÃO?", "PRISÃO?", "vermelho"),
               "C": ("5 ANOS DEPOIS", "5 ANOS", "amarelo")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "A carta dizia|*PRISÃO*|por não pagar|o *CARTÃO*!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-27 17:00"
PUBLICA_TXT = "domingo, 27/12, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "sexta, 25/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-25T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a pessoa a ESQUERDA com as maos na cabeca, em panico; ao centro e a direita, um
# cartao de credito grande e inclinado com um carimbo vermelho, o medidor de pontuacao caindo e contas voando; o texto em cima).
CAPA = (_J, "Flat 2D cartoon on a dark navy blue background. LEFT third: Jessica (the young woman from the reference) with both hands on "
            "her head, panicking, mouth open, small red alert marks around her head. CENTER-RIGHT: a huge tilted black credit card with a "
            "big red rubber-stamp shape (an empty red rectangle, no letters) across it; on the right, a credit score gauge with the needle "
            "falling into red and paper bills with a red dollar sign flying away. Leave the TOP area empty for the title text.", "panico-cartao")
CAPAS_TESTE = [
    (_JT, "TENSION mood, night, a single yellow lamp. Jessica (the young woman from the first reference) holds out an opened letter with "
          "red lines, scared; Tiao (the man from the second reference) reads it, calm. Leave the top third empty for the title text.",
          "carta-prisao"),
    (_J, "A calendar with pages flying off, a credit card bill growing bigger and bigger on each page; Jessica (the young woman from the "
         "reference) on the right, looking older and tired. Leave the top third empty for the title text.", "calendario-cinco-anos"),
]
DESC = ("Dez da noite: a Jéssica, 22 anos, bateu no portão do Tião com três faturas do cartão e uma carta de cobrança que falava em "
        "«prisão». Naquela noite, na varanda, eles fizeram o caminho inteiro de uma fatura que nunca é paga.\n\n"
        "Neste vídeo, passo a passo: o dia seguinte (multa de até 2%, CDC art. 52), o rotativo e o teto da Lei 14.690/2023 (juros e "
        "encargos até o valor original), o nome negativado com aviso por escrito (CDC art. 43), a dívida vendida, o que o cobrador não "
        "pode fazer (CDC art. 42), o Registrato do Banco Central, o processo (CPC arts. 335 e 344), bloqueio de conta e penhora (CPC art. "
        "833), por que não existe prisão por dívida (Constituição, art. 5º, LXVII), os 5 anos (Código Civil arts. 202 e 206) e a lei do "
        "superendividamento (CDC art. 104-A). Conteúdo informativo, não substitui orientação jurídica: a Defensoria Pública e o Procon "
        "ajudam de graça.")
TAGS = ["o que acontece se não pagar o cartão de crédito", "dívida de cartão de crédito", "rotativo do cartão", "nome sujo",
        "pode ser preso por dívida", "prescrição de dívida", "Registrato", "cobrança abusiva", "superendividamento",
        "renegociação de dívidas", "educação financeira", "Tião Poupador"]
PERGUNTA = "Qual é a carta que está fechada na sua gaveta hoje? Você vai abrir essa semana?"
GIF = "foto"
