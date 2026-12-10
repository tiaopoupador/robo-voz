# Cenas do video 19 MODELADO (longo so motion: Ela Ficou com a Casa no Divorcio. 10 Anos Depois Descobriu o Que o Tiao Construiu).
# Roteiro: roteiros/19-casa-do-divorcio.md. 10/12/2026: modelo Tuco Investe «Ela Ficou com a Casa no Divorcio · 10 Anos Depois, Ela
# Descobriu o Que Voce Construiu», 695 mil views (ficha 19-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com gente e as capas saem da Manus.
# As duas trilhas lado a lado (a casa caindo, o guardado subindo, 2016 a 2026) e as contas sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v11.cenas import JOVEM
from fabrica.videos.v16.cenas import IMG as _I16, SINDICO
from fabrica.videos.v17.cenas import IMG as _I17

IMG = {k: _I9[k] for k in ("portaria", "rua-tiao")}
IMG["portao-tiao"] = _I16["portao-tiao"]
IMG["varanda-noite"] = _I17["varanda-noite"]
IMG["casa-valeria-2016"] = ("cf", "", "Sunny day, a beautiful two-story house with a small garden, a new wooden gate and flower boxes in a nice "
                            "Brazilian neighborhood, FLASHBACK warm faded colors." + VAZIO)
IMG["quartinho-2016"] = ("cf", "", "FLASHBACK warm faded colors, night, a tiny simple rented room in Brazil: a single bed, a small wardrobe, a "
                         "doorman uniform hanging on a nail, a phone charging on a plastic chair." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg"
_VT = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_C = "cida-ficha.jpg + tiao-ficha-oficial.jpg"
RENATO = ("Renato, Valeria's ex-husband: Brazilian man about 40, light skin, gelled dark hair, a tight dress shirt, a gold watch, a car "
          "key spinning on his finger")
TIAO20 = JOVEM.replace("18", "20") if "18" in JOVEM else JOVEM
IMG.update({
 "meta-caixas-2016":   ("meta", _V,  "cf:portaria"),
 "meta-valeria-hoje":  ("meta", _VT, "cf:portao-tiao"),
 "meta-portaria-hoje": ("meta", _VT, "cf:portaria"),
 "meta-chave-nova":    ("meta", _V,  "cf:casa-valeria-2016"),
 "meta-quartinho":     ("meta", "nenhuma", "cf:quartinho-2016"),
 "meta-gerente":       ("meta", _V,  "cf:casa-valeria-2016"),
 "meta-renato-carro":  ("meta", "nenhuma", "cf:portaria"),
 "meta-carro-velho":   ("meta", _T,  "cf:rua-tiao"),
 "meta-carta-cartorio":("meta", _V,  "cf:casa-valeria-2016"),
 "meta-vende-se":      ("meta", _V,  "cf:casa-valeria-2016"),
 "meta-varanda-ouve":  ("meta", _VT, "cf:varanda-noite"),
 "meta-ri-chora":      ("meta", _VT, "cf:varanda-noite"),
 "meta-cida-video":    ("meta", _C,  "cf:portao-tiao"),
})
PEDIDO = {
 "meta-caixas-2016": f"FLASHBACK in warm faded colors, the marble lobby of an elegant building. Valeria (the woman from the reference) but "
                     f"10 years younger, about 26, nervous and harsh, drops three cardboard boxes on the counter and points at {TIAO20}, "
                     "a very young doorman in a uniform too big for him, who looks down, hurt. No readable text.",
 "meta-valeria-hoje": "Night at the small iron gate of a simple house, one yellow lamp. Valeria (the woman from the first reference) with "
                      "red eyes asks something, arms crossed; Tiao (the man from the second reference, t-shirt) listens, calm. No readable text.",
 "meta-portaria-hoje": f"Daytime, the marble lobby of an elegant building. Valeria (the woman from the first reference) holding a folder "
                       f"stops in shock, looking at Tiao (the man from the second reference, doorman uniform) behind the counter; {SINDICO}, "
                       "walks by smiling. No readable text.",
 "meta-chave-nova": "FLASHBACK in warm faded colors. Valeria (the woman from the reference) at about 26 opens the gate of a beautiful "
                    "two-story house with a new key, smiling; delivery men carry a big new sofa behind her. No readable text.",
 "meta-quartinho": f"FLASHBACK in warm faded colors, night, a tiny rented room. {TIAO20}, sits on the single bed looking seriously at his "
                   "phone, adding numbers, a doorman uniform hanging on a nail. No readable text.",
 "meta-gerente": "FLASHBACK in warm faded colors, a bank office desk. A smiling bank manager shows a paper with a small drawing of a house to "
                 "Valeria (the woman from the reference, about 27), who signs it, relieved. No readable text.",
 "meta-renato-carro": f"FLASHBACK in warm faded colors, the marble lobby of an elegant building. {RENATO}, leans on the counter offering "
                      f"a car brochure to {TIAO20}, behind the counter, who shakes his head politely. No readable text.",
 "meta-carro-velho": "FLASHBACK in warm faded colors, a sunny street. Tiao (the man from the reference) but younger, about 23, in flip-flops, "
                     "washes an old small square WHITE 2001 sedan with a sponge, proud and smiling. No readable text.",
 "meta-carta-cartorio": "FLASHBACK in faded colors, the door of a beautiful two-story house. Valeria (the woman from the reference, about 28) "
                        "opens an official letter and goes pale, a hand on her chest. No readable text.",
 "meta-vende-se": "FLASHBACK in faded colors. Valeria (the woman from the reference, about 28) stands on the sidewalk looking at a FOR SALE "
                  "sign (a red sign with NO readable text) tied to the gate of her beautiful house, eyes wet. No readable text.",
 "meta-varanda-ouve": "Night, a small porch lit by a yellow lamp. Valeria (the woman from the first reference) sits with a coffee mug in her "
                      "hands, eyes down, listening; Tiao (the man from the second reference) talks calmly. No readable text.",
 "meta-ri-chora": "Night, a small porch lit by a yellow lamp. Valeria (the woman from the first reference) laughs and cries at the same "
                  "time, wiping her eye with her sleeve; Tiao (the man from the second reference) looks at her with a shy half smile. "
                  "No readable text.",
 "meta-cida-video": "Morning at the small iron gate of a simple house. Dona Cida (the old lady from the first reference), worried, holds "
                    "out her phone; Tiao (the man from the second reference, mustard polo) opens the gate. The phone screen is NOT "
                    "visible. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Ela Ficou com a Casa no Divórcio. 10 Anos Depois Descobriu o Que o Tião Construiu"
MODELO = {"id": "r7V7L601y_g", "canal": "@tucoinveste", "vezes": 0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "10 ANOS DEPOIS"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("10 ANOS DEPOIS", "10 ANOS", "amarelo"), "B": ("NUNCA VAI TER NADA?", "NADA?", "vermelho"),
               "C": ("ELA FICOU COM A CASA", "CASA", "amarelo")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Ela disse ao porteiro:|*NUNCA VAI TER NADA*.|10 anos depois,|ela *DESCOBRIU*!"
REELS_EMOJI = "1f62e"
PUBLICA = "2026-12-30 18:00"
PUBLICA_TXT = "quarta, 30/12, às 18h (Brasília, 21h em Lisboa)"
PRAZO = "segunda, 28/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-28T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a ESQUERDA, em primeiro plano, ele de lado com uma caixa de papelao nos bracos,
# triste; a DIREITA, ao fundo, ela na porta de uma casa bonita com varanda e arvore, a mao na cintura e um molho de chaves erguido).
CAPA = (_VT, "Flat 2D cartoon, sunny day. LEFT foreground: Tiao (the man from the second reference) but younger, in a doorman uniform, "
             "holding a cardboard box, sad, looking sideways. RIGHT background: Valeria (the woman from the first reference) about 26, at "
             "the door of a beautiful two-story house with a porch and a big tree, one hand on her hip, the other raising a bunch of "
             "keys, smug. Leave the TOP-LEFT area empty for the title text.", "caixa-e-chaves")
CAPAS_TESTE = [
    (_VT, "TENSION mood, the marble lobby of an elegant building: Valeria (the woman from the first reference) stops in shock, a hand on "
          "her mouth, looking at Tiao (the man from the second reference, doorman uniform) behind the counter, calm. Leave the top third "
          "empty for the title text.", "reconhece"),
    (_V, "Split image: LEFT, a beautiful house with a red FOR SALE sign (no letters) and Valeria (the woman from the reference) crying; "
         "RIGHT, a small simple house with a porch, warm light, a white chipped mug on the step. Leave the top third empty for the title "
         "text.", "duas-casas"),
]
DESC = ("Dez anos atrás, ela ficou com a casa no divórcio e disse ao porteiro de vinte anos: «Você vai passar a vida abrindo portão para "
        "os outros. Nunca vai ter um que seja seu.» Dez anos depois, ela perdeu a casa, paga aluguel, e descobriu quem era aquele porteiro.\n\n"
        "Neste vídeo, os dois caminhos lado a lado, de 2016 a 2026: o empréstimo com a casa em garantia (Lei 9.514/1997: intimação de 15 "
        "dias, a casa no nome do banco, leilão), o custo efetivo total (Resolução CMN 4.881/2020), e as sete decisões do Tião, que não "
        "ficou rico, ficou livre. Estudos: Brickman e outros (1978) e Norton, Mochon e Ariely (2012). Conteúdo educativo, não é "
        "orientação jurídica nem de investimento.")
TAGS = ["divórcio e dinheiro", "ficou com a casa no divórcio", "empréstimo com garantia de imóvel", "alienação fiduciária",
        "reserva de emergência", "como sair do zero", "porteiro", "história de superação", "educação financeira", "Tião Poupador"]
PERGUNTA = "Das sete decisões, qual você ainda não tomou? Só o número, de 1 a 7."
GIF = "foto"
