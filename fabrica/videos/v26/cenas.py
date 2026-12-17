# Cenas do video 26 MODELADO (longo so motion: A Classe Media Alta Esta Quebrada e Ninguem Quer Admitir).
# Roteiro: roteiros/26-classe-media-alta.md. 17/12/2026: modelo Conversa com Barsi, mesmo titulo, _BzTYsn7s-c, 152 mil views, 13,7x
# (o original do Fala Barsi, TguCTXl1ag0, ficou privado; ficha 26-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS; as cenas com gente e as capas saem da Manus (Ed, 17/12: sem Cloudflare a completar).
# Motion: o cartao preto girando, o calendario dos cinco dias, a PILHA DE CARTAS REGISTRADAS (aviso de recebimento), AS DUAS COLUNAS
# no vidro embacado da guarita (TEM x DEVE, menos R$ 182.000), a conta do livro (idade x renda / 10), o salario com 69% em vermelho, a
# viagem de US$ 9.000 virando R$ 51.930, o rotativo de 446% ao ano, e os TRES CORTES no verso da ordem do juiz.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import VAZIO
from fabrica.videos.v14.cenas import FABIANO
from fabrica.videos.v16.cenas import IMG as _I16, SINDICO
from fabrica.videos.v19.cenas import RENATO
from fabrica.videos.v24.cenas import IMG as _I24

IMG = {k: _I24[k] for k in ("portaria", "portaria-balcao")}
for k in ("garagem-noite", "onibus", "portao-tiao"): IMG[k] = _I16[k]
IMG["guarita-noite"] = ("cf", "", "Night, the small glass booth at the entrance of an underground garage of an elegant building: a fogged "
                        "glass door, a wooden crate, a desk lamp, a key cabinet, the dark garage behind." + VAZIO)
IMG["hall-manha"] = ("cf", "", "Morning, the marble lobby of an elegant apartment building: an elevator with brass doors, a white porter's "
                     "desk, a big glass front door, plants." + VAZIO)
IMG["ponto-garoa"] = ("cf", "", "6 a.m., a bus stop on a city sidewalk in front of an elegant building, light drizzle, wet pavement "
                      "reflecting the street lamps, a simple metal shelter." + VAZIO)
IMG["loja-relogio"] = ("cf", "", "Daytime, a small used-watch and jewelry shop in downtown Brazil: a glass counter with old watches, a small "
                       "scale, a bright lamp, a BLANK wall (no logos, no letters)." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_J = "jessica-ficha.jpg + tiao-ficha-oficial.jpg"
RENATO_ROUPAO = ("Renato: Brazilian man about 40, light skin, gelled dark hair now messy, a dark bathrobe, barefoot, a gold watch")
RENATO_SIMPLES = ("Renato: Brazilian man about 40, light skin, dark hair combed simply, a plain grey hoodie, NO watch, tired eyes")
OFICIAL = "a court officer: Brazilian man about 50, a dark vest with a badge, holding a stamped paper"
MORADORAS = "two women residents about 35 with gym bags, elegant"
IMG.update({
 "meta-guincho-braco":  ("meta", _T, "cf:garagem-noite"),
 "meta-cartao-preto":   ("meta", _T, "cf:garagem-noite"),
 "meta-oficial-papel":  ("meta", "nenhuma", "cf:garagem-noite"),
 "meta-cartas-ar":      ("meta", _T, "cf:portaria-balcao"),
 "meta-hall-renato":    ("meta", "nenhuma", "cf:hall-manha"),
 "meta-hall-riso":      ("meta", _T, "cf:hall-manha"),
 "meta-guarita-vidro":  ("meta", _T, "cf:guarita-noite"),
 "meta-renato-maos":    ("meta", "nenhuma", "cf:guarita-noite"),
 "meta-viagem-foto":    ("meta", "nenhuma", "cf:hall-manha"),
 "meta-ordem-verso":    ("meta", _T, "cf:guarita-noite"),
 "meta-relogio-loja":   ("meta", "nenhuma", "cf:loja-relogio"),
 "meta-ponto-fila":     ("meta", _T, "cf:ponto-garoa"),
 "meta-fabiano-vidro":  ("meta", "nenhuma", "cf:hall-manha"),
 "meta-copos-lata":     ("meta", _T, "cf:guarita-noite"),
 "meta-jessica-portao": ("meta", _J, "cf:portao-tiao"),
})
PEDIDO = {
 "meta-guincho-braco": f"5 a.m., an underground garage of an elegant building, a tow truck with a spinning yellow light lifting the front of "
                       f"a black pickup truck. {RENATO_ROUPAO}, grabs the arm of Tiao (the man from the reference, doorman uniform), "
                       "whispering, desperate; Tiao listens, serious. No readable text, no license plate letters.",
 "meta-cartao-preto": f"Close-up in a garage at night: the hands of {RENATO_ROUPAO}, close the hand of Tiao (the man from the reference, "
                      "doorman uniform) around a black credit card with a golden stripe; yellow tow-truck light on their faces. No "
                      "readable text, no brand.",
 "meta-oficial-papel": f"An underground garage at night, a tow truck behind. {OFICIAL}, shows the paper to {RENATO_ROUPAO}, who reads it "
                       "with a hand on his forehead. No readable text.",
 "meta-cartas-ar": "Daytime, the porter's desk of an elegant building: a pile of registered letters held by a rubber band, small yellow "
                   "return-receipt cards on top; Tiao (the man from the reference, doorman uniform) signs one yellow card while a mail "
                   "carrier waits. No readable text, no logos.",
 "meta-hall-renato": f"The marble lobby of an elegant building, morning. {RENATO}, in dark sunglasses, walks in carrying shopping bags, "
                     "proud; two residents waiting for the elevator look at him admiringly. No readable text, no brands.",
 "meta-hall-riso": f"7:30 a.m., the marble lobby of an elegant building. {FABIANO}, laughs loudly pointing at the porter's desk; "
                   f"{SINDICO}, stands beside him, uncomfortable; {MORADORAS}, giggle; Tiao (the man from the reference, doorman uniform) "
                   "stands behind the desk, calm, his face warm. No readable text.",
 "meta-guarita-vidro": f"11 p.m., a small glass booth at a garage entrance. {RENATO_SIMPLES}, sits on a wooden crate; Tiao (the man from "
                       "the reference, doorman uniform) draws a vertical line with his finger on the FOGGED glass door, two columns. No "
                       "readable text.",
 "meta-renato-maos": f"Night, a small glass booth at a garage entrance. {RENATO_SIMPLES}, sits on a wooden crate with both hands over his "
                     "face, a desk lamp lighting him from the side. No readable text.",
 "meta-viagem-foto": "Memory in faded colors: a smiling well-dressed Brazilian family (a man about 40 with gelled hair and a gold watch, "
                     "a woman, a teenager) taking a selfie at a GENERIC theme park entrance with palm trees and colorful flags (no "
                     "castle, no characters, no logos). No readable text.",
 "meta-ordem-verso": f"Night, a small glass booth. {RENATO_SIMPLES}, writes with a thick pen on the blank back of a stamped paper resting "
                     "on his knee; Tiao (the man from the reference, doorman uniform) holds a flashlight over the paper. No readable text.",
 "meta-relogio-loja": f"Daytime, a small used-watch shop. {RENATO_SIMPLES}, slides a gold wristwatch across a glass counter to an old "
                      "shopkeeper with a loupe, looking away from his own empty wrist. No readable text, no logos.",
 "meta-ponto-fila": f"6 a.m., light drizzle, a bus stop in front of an elegant building. Tiao (the man from the reference, with a backpack) "
                    f"stands in line; right behind him, {RENATO_SIMPLES}, in a plain jacket, hands in pockets, a bus arriving full. No "
                    "readable text.",
 "meta-fabiano-vidro": f"Morning, the marble lobby of an elegant building. {FABIANO}, stands behind the big glass front door, holding his "
                       "car key, watching something outside in silence, thoughtful. No readable text.",
 "meta-copos-lata": f"Night, a small glass booth at a garage entrance, the glass now clean. {RENATO_SIMPLES}, hands a dented tin cup of "
                    "coffee to Tiao (the man from the reference, doorman uniform), both with a tired small smile, a thermos on the desk. "
                    "No readable text.",
 "meta-jessica-portao": "Night, the small iron gate of a simple one-story house under a yellow porch light. Jessica (the young woman from "
                        "the reference) holds out her phone with the screen lit toward Tiao (the man from the reference, with a backpack), "
                        "who just arrived; she looks hopeful and serious. The screen is NOT readable.",
}
VAZIOS = set()
NOMES = {}
TITULO = "A Classe Média Alta Está Quebrada e Ninguém Quer Admitir"
MODELO = {"id": "_BzTYsn7s-c", "canal": "@conversacombarsi", "vezes": 13.7}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "RICO DE GUINCHO?"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("GANHA 10× MAIS E ESTÁ QUEBRADO", "QUEBRADO", "amarelo"), "B": ("MENOS R$ 182 MIL", "R$ 182 MIL", "vermelho"),
               "C": ("PARECE RICO?", "PARECE", "amarelo")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Ganha *10×* mais|que o porteiro.|E a caminhonete|saiu de *GUINCHO*."
REELS_EMOJI = "1f62e"
PUBLICA = "2027-02-06 17:00"
PUBLICA_TXT = "sábado, 06/02, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "quinta, 04/02 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2027-02-04T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a ESQUERDA, o rosto grande de um homem serio com a mao no queixo, olhando para
# quem ve; a DIREITA, o texto grande em blocos com uma palavra em destaque; uma seta amarela curva apontando para ele; fundo escuro).
CAPA = ("nenhuma", f"Flat 2D cartoon, dark night background with a faint yellow tow-truck light. LEFT: a big close portrait of "
                   f"{RENATO_ROUPAO}, chin on his hand, worried, looking at the viewer; behind him, small, a black pickup truck hanging "
                   "from a tow truck. A curved yellow arrow points at him from the bottom right. Leave the RIGHT half empty for the title "
                   "text.", "rosto-e-guincho")
CAPAS_TESTE = [
    ("nenhuma", "Alert mood, a fogged glass door at night with two columns drawn by a finger, the right column longer, a big red minus "
                "sign at the bottom; a black credit card leaning on the glass. Leave the top third empty for the title text.",
     "duas-colunas"),
    (_T, f"DRAMA mood, dawn in an underground garage: {RENATO_ROUPAO}, barefoot, presses a black credit card into the hand of Tiao (the "
         "man from the reference, doorman uniform) while a tow truck lifts a black pickup behind them. Leave the top third empty for the "
         "title text.", "cartao-na-mao"),
]
DESC = ("Cinco da manhã, na garagem de um prédio chique: um guincho leva a caminhonete preta do Renato, dono de revenda de carros, que "
        "ganha dez vezes o salário do porteiro. De roupão, ele entrega ao Tião o cartão de crédito preto: «Guarda isso. Se ficar comigo, "
        "eu passo.»\n\n"
        "Neste vídeo: a busca e apreensão do carro financiado e os cinco dias para pagar a dívida inteira (Decreto-Lei 911/1969), as "
        "cartas registradas que o porteiro assina, as duas colunas (o que tem e o que deve), a conta do livro «O Milionário Mora ao Lado» "
        "(Stanley e Danko, 1996), quanto as famílias devem e quanto da renda vai para a dívida (Banco Central), o rotativo do cartão a "
        "quase 446% ao ano e o teto da Lei 14.690/2023. A história é ficção; as leis e as taxas são as oficiais.")
TAGS = ["classe média alta", "classe média quebrada", "parece rico mas está quebrado", "endividamento", "rotativo do cartão",
        "busca e apreensão", "patrimônio líquido", "educação financeira", "Tião Poupador"]
PERGUNTA = "Na sua conta, qual coluna é maior: a do que você tem ou a do que você deve? Escreve só «tem» ou «deve»."
GIF = "foto"
