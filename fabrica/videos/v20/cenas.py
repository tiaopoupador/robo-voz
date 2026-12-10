# Cenas do video 20 MODELADO (Tiao Conversa: Aviso Para Quem Tem Poupanca: o Que Os Bancos Fazem Com Ela).
# Roteiro: roteiros/20-aviso-poupanca.md. 10/12/2026: modelo MEU INSS BRASIL «AVISO URGENTE DOS BANCOS para quem possui CONTA POUPANCA»,
# 293 mil views (ficha 20-preparo.md).
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus; o DETECTOR DE AVISO (tres luzes), os cem reais divididos (65, 20, 15),
# os sinais do golpe (PRESSA, LINK, SENHA) e as contas sao motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v16.cenas import IMG as _I16
from fabrica.videos.v17.cenas import IMG as _I17
from fabrica.videos.v18.cenas import MARTA

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG.update({k: _I9[k] for k in ("rua-tiao", "portaria")})
IMG["portao-tiao"] = _I16["portao-tiao"]
IMG["cozinha-cida"] = _I17["cozinha-cida"]
IMG["fila-1990"] = ("cf", "", "FLASHBACK in old faded sepia colors, 1990, the closed glass door of a Brazilian bank branch on a city "
                    "street, a metal gate half down." + VAZIO)
IMG["casa-interior"] = ("cf", "", "FLASHBACK warm faded colors, a simple old wooden table in a small house in the Brazilian countryside, "
                        "a window with a dirt road outside." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_C = "cida-ficha.jpg"
_CT = "cida-ficha.jpg + tiao-ficha-oficial.jpg"
NAIR = ("Dona Nair, Tiao's mother: Brazilian woman about 67, brown skin, grey hair in a bun, ROUND glasses, a tape measure around her "
        "neck, a simple dress")
IMG.update({
 "meta-portao-video":  ("meta", _CT, "cf:portao-tiao"),
 "meta-le-video":      ("meta", _CT, "cf:portao-tiao"),
 "meta-marta-manda":   ("meta", "nenhuma", "cf:cozinha-cida"),
 "meta-chave-casa":    ("meta", "nenhuma", "cf:rua-tiao"),
 "meta-cida-olhos":    ("meta", _C,  "cf:portao-tiao"),
 "meta-cida-1990":     ("meta", _C,  "cf:fila-1990"),
 "meta-link":          ("meta", _CT, "cf:portao-tiao"),
 "meta-guarda-cel":    ("meta", _C,  "cf:portao-tiao"),
 "meta-rosto-cel":     ("meta", _T,  "cf:portaria"),
 "meta-cida-telefone": ("meta", _CT, "cf:cozinha-cida"),
 "meta-cel-toca":      ("meta", _CT, "cf:cozinha-cida"),
 "meta-caixa-avo":     ("meta", "nenhuma", "cf:casa-interior"),
})
PEDIDO = {
 "meta-portao-video": "Early morning at the small iron gate of a simple house. Dona Cida (the old lady from the first reference), worried, "
                      "holds out her phone with a trembling hand; Tiao (the man from the second reference, mustard polo) opens the gate. "
                      "The phone screen is NOT visible. No readable text.",
 "meta-le-video": "The same gate in the morning. Tiao (the man from the second reference) watches the phone seriously, frowning; Dona Cida "
                  "(the old lady from the first reference) sits on a simple porch chair with her handbag on her lap, anxious. The phone "
                  "screen is NOT visible. No readable text.",
 "meta-marta-manda": f"FLASHBACK in slightly faded colors, the old kitchen with the red checkered tablecloth. {MARTA}, looks worried at "
                     "her phone and taps to forward a message, with care. The screen is NOT visible. No readable text.",
 "meta-chave-casa": "A simple residential street in Brazil, sunny. A young Brazilian family (a mother, a father and a small child) receives "
                    "the keys of a small new house from a man in a shirt, all smiling. No readable text.",
 "meta-cida-olhos": "Close-up at a small gate in the morning. Dona Cida (the old lady from the reference) with wide eyes behind her glasses, "
                    "surprised and thoughtful, a hand on her chest. No readable text.",
 "meta-cida-1990": "FLASHBACK in old faded sepia colors, 1990, a queue at the closed door of a bank. Dona Cida from the reference but about "
                   "35 years old (dark hair, no wrinkles), simple dress, a hand over her mouth, shocked. No readable text.",
 "meta-link": "Close-up of hands at a gate: Tiao (the man from the second reference) holds Dona Cida's phone away from her, shaking his "
              "head seriously; Dona Cida (the old lady from the first reference) looks at him, startled. The phone screen is NOT visible. "
              "No readable text.",
 "meta-guarda-cel": "At a small gate in the morning. Dona Cida (the old lady from the reference) puts her phone back in her handbag, "
                    "serious and firm, nodding. No readable text.",
 "meta-rosto-cel": "The marble lobby of an elegant building. Tiao (the man from the reference, doorman uniform) behind the counter unlocks "
                   "his phone by looking at it (face unlock), calm. The screen is NOT visible. No readable text.",
 "meta-cida-telefone": "The old kitchen with the red checkered tablecloth. Dona Cida (the old lady from the first reference) talks on the "
                       "phone, firm and smiling, dictating a message; Tiao (the man from the second reference) drinks coffee beside her, "
                       "amused. No readable text.",
 "meta-cel-toca": "The same old kitchen. Tiao (the man from the second reference) stands up, looking at his ringing phone on the table, "
                  "surprised; Dona Cida (the old lady from the first reference) laughs beside him. The screen is NOT visible. No readable text.",
 "meta-caixa-avo": f"FLASHBACK warm faded colors, a simple wooden table in a countryside house. {NAIR}, holds an open old wooden box; "
                   "inside, a worn hardcover notebook and old banknotes of the 1980s with no readable text. She looks moved. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Aviso Para Quem Tem Poupança: o Que Os Bancos Fazem Com Ela"
MODELO = {"id": "hSPc6Hl1Al8", "canal": "@meuinssbrasil", "vezes": 0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "AVISO PARA QUEM TEM POUPANÇA"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("AVISO PARA QUEM TEM POUPANÇA", "POUPANÇA", "amarelo"), "B": ("O BANCO USA O SEU DINHEIRO", "SEU DINHEIRO", "amarelo"),
               "C": ("NÃO CLIQUE NESSE LINK", "NÃO CLIQUE", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "*AVISO URGENTE*|para quem tem|poupança:|é *VERDADE*?"
REELS_EMOJI = "1f6a8"
PUBLICA = "2027-01-01 10:00"
PUBLICA_TXT = "sexta, 01/01, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "quarta, 30/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-30T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a fachada de um banco azul no alto, o texto grande a ESQUERDA, o objeto grande
# inclinado a DIREITA). Nenhuma marca de banco real: fachada e cartao sem letras.
CAPA = ("nenhuma", "Flat 2D cartoon, bright day. In the background, the facade of a generic blue bank branch with an orange stripe and a "
                   "BLANK sign (no letters, no logo). On the RIGHT, big and tilted, a smartphone showing a big red warning triangle and a "
                   "gold coin piggy bank, glowing. Leave the LEFT half empty for the title text.", "banco-e-celular")
CAPAS_TESTE = [
    (_C, "TENSION mood, close-up: Dona Cida (the old lady from the reference) holds her phone with both hands, worried, the screen lighting "
         "her face in red. Leave the top third empty for the title text.", "cida-assustada"),
    ("nenhuma", "ALERT mood, dark background: a big cartoon phone with a green button blinking and a fishing hook coming out of the screen, "
                "a red glow. Leave the top third empty for the title text.", "anzol"),
]
DESC = ("Sete da manhã: a Dona Cida, cento e três mil guardados, recebe um vídeo de «aviso urgente para quem tem poupança» e bate no "
        "portão do Tião. É verdade que os bancos mexem na poupança?\n\n"
        "Neste Tião Conversa: para onde vai cada cem reais da poupança (65 para o crédito de casa, 20 para o Banco Central, pelas regras "
        "descritas no voto do Conselho Monetário Nacional de outubro de 2025), o que muda de verdade com o novo modelo do crédito "
        "imobiliário, que vale por inteiro a partir de janeiro de 2027, quanto a poupança rende pela Lei 8.177/1991, a garantia do FGC "
        "(até R$ 250 mil por CPF, por grupo de banco) e a Constituição, art. 62. E o golpe do link no fim do vídeo. Conteúdo educativo, "
        "não é recomendação de investimento.")
TAGS = ["poupança", "aviso para quem tem poupança", "poupança 2027", "o que o banco faz com a poupança", "rendimento da poupança",
        "golpe do link", "FGC", "crédito imobiliário", "educação financeira", "Tião Conversa", "Tião Poupador"]
PERGUNTA = "De que cidade você está assistindo? Já recebeu um aviso urgente desses? Escreve a cidade e «recebi» ou «nunca recebi»."
GIF = "foto"
PLAYLIST = "tiao-conversa"
