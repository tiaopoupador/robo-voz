# Cenas do video 13 MODELADO (Tiao Conversa: A Crise de 2027 Vai Quebrar Muita Gente (Mas Pode Salvar o Seu Bolso)).
# Roteiro: roteiros/13-a-crise-de-2027.md. 10/12/2026: modelo Prosa que Rende «A CRISE DE 2027 VAI QUEBRAR MUITA GENTE (MAS PODE
# ENRIQUECER VOCE)», 360x (ficha 13-preparo.md). Sem eleicao, sem partido.
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus, com as fichas dos personagens; a balanca da taxa e as contas, em motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG.update({k: _I9[k] for k in ("portaria", "mercadinho")})
IMG["lojas-construcao"] = ("cf", "", "A busy Brazilian street with a big building materials store: piles of bricks, bags of cement, sand trucks "
                           "parked at the door, a blank sign board with NO words, sunny day." + VAZIO)
IMG["quadro-aviso"] = ("cf", "", "A staff room of an elegant apartment building: a cork board on the wall with a few pinned sheets of paper "
                       "(NO readable words), lockers, a bench, cold fluorescent light." + VAZIO)
IMG["elevador"] = ("cf", "", "Night, the elegant lobby of an apartment building: a golden elevator door half open, marble floor, a reception "
                   "counter with a small old radio." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_L = "lourival-ficha.jpg + tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_R = "rafa-ficha.jpg + tiao-ficha-oficial.jpg"
# gente sem ficha: descrita sempre igual, para sair a mesma em todas as imagens (o Henrique e igual ao do video 12)
HENRIQUE = ("Henrique, a rich resident: Brazilian man about 55, white skin, grey slicked-back hair, a wrinkled dark grey suit with the tie "
            "loose, pale and worried face, a smartphone squeezed in his hand")
GILMAR = "Gilmar, the night doorman: Brazilian man about 40, dark skin, shaved head, a navy-blue doorman jacket with a plain badge (no text)"
ROSE = "Rose, the building cleaner: Brazilian woman about 45, brown skin, black hair in a bun, a light-green cleaning uniform"
IMG.update({
 "meta-henrique-pede":  ("meta", _T, "cf:portaria"),
 "meta-jornal-conta":   ("meta", _T, "cf:portaria"),
 "meta-vestiario":      ("meta", "nenhuma", "cf:quadro-aviso"),
 "meta-lourival":       ("meta", _L, "cf:mercadinho"),
 "meta-valeria-degrau": ("meta", _V, "cf:fundo-banquinho"),
 "meta-henrique-sexta": ("meta", _T, "cf:portaria"),
 "meta-natal-tia":      ("meta", _R, "cf:fundo-banquinho"),
})
PEDIDO = {
 "meta-henrique-pede": f"6 a.m., the elegant lobby of an apartment building, marble floor, cold early-morning light. {HENRIQUE}, leans over "
                       "the reception counter, asking something urgently, almost begging. Behind the counter, Tiao (the man from the "
                       "reference, mustard polo) listens, serious and calm. A small old radio on the counter. No readable text.",
 "meta-jornal-conta": f"Close view of a reception counter of an elegant building: Tiao (the man from the reference, mustard polo) writes "
                      f"numbers with a pen on the white margin of a folded newspaper (scribbles NOT readable). On the other side, {HENRIQUE}, "
                      "looks at the paper and swallows hard. No readable text.",
 "meta-vestiario": f"Night, a staff locker room of an apartment building, cold fluorescent light, grey lockers and a bench. {GILMAR}, sits on "
                   f"the bench with his head down, holding a CRUMPLED credit card bill. {ROSE}, stands next to him and offers him a pen, firm "
                   "and kind. No readable text.",
 "meta-lourival": "Late afternoon inside a small simple Brazilian neighborhood grocery store. Behind the wooden counter, Seu Lourival (the man "
                  "from the reference), reading glasses on the tip of his nose, looks worried at a paper bill; in front of the counter, Tiao "
                  "(the man from the reference, mustard polo) listens. Then Seu Lourival smiles proudly showing his phone (screen glowing, no "
                  "readable text). No readable text.",
 "meta-valeria-degrau": "Night, the small simple porch of Tiao's modest house, warm yellow light. Valeria (the woman from the reference) sits "
                        "on the porch step, holding her phone toward Tiao (screen glowing, no readable text), a hopeful face. Tiao (the man "
                        "from the reference, mustard polo) sits on a plastic chair, explaining with one hand. No readable text.",
 "meta-henrique-sexta": "Friday afternoon, the elegant lobby of an apartment building. Henrique, a rich resident (Brazilian man about 55, white "
                        "skin, grey slicked-back hair), now WITHOUT a suit, in a simple light-blue shirt, tired but relieved, leans on the "
                        "reception counter talking to Tiao (the man from the reference, mustard polo), who listens with a small respectful "
                        "smile. No readable text.",
 "meta-natal-tia": "Christmas lunch in a simple house in the Brazilian countryside: a LONG table full of food (roast, rice, salad, a "
                   "panettone), many relatives around it, a tropical garden through the window. In the middle of the table, Rafa (the man "
                   "from the first reference) stands up tapping a fork on his glass, about to announce something; the whole family turns "
                   "toward Tiao (the man from the second reference, mustard polo), who freezes with a fork in his hand. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "A Crise de 2027 Vai Quebrar Muita Gente (Mas Pode Salvar o Seu Bolso)"
MODELO = {"id": "jteQALu5ao0", "canal": "@ProsaqueRende", "vezes": 360}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "FAÇA ISSO ANTES DE 2027"
CAPA_LETRAS = {"A": ("FAÇA ISSO ANTES DE 2027", "ANTES DE 2027", "vermelho"), "B": ("DEVE NO CARTÃO? CUIDADO", "CUIDADO", "vermelho"),
               "C": ("A TAXA É UMA SÓ", "UMA SÓ", "amarelo"), "D": ("O RICO PEDIU AO PORTEIRO", "PORTEIRO", "amarelo")}
VINHETA = 3  # a vinheta entra depois da fala 3 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "O homem mais *RICO*|do prédio pediu|*R$ 30 MIL*|ao porteiro!"
REELS_EMOJI = "1f62e"
PUBLICA = "2026-12-22 10:00"
PUBLICA_TXT = "terça, 22/12, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "domingo, 20/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-20T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o personagem a direita, pensativo, com a mao no queixo; a seta vermelha
# caindo atras; moedas empilhadas embaixo a esquerda; o texto grande a esquerda).
CAPA = (_T, "Bold YouTube thumbnail, dark navy background with a faint stock-market chart. A BIG RED ARROW falling diagonally from the top "
            "left to the right. On the RIGHT third, big: Tiao (mustard polo) with one hand on his chin, thoughtful and serious, looking at "
            "the viewer. Bottom left: stacks of Brazilian coins and a credit card. Leave the LEFT two-thirds empty for the title text.",
        "seta-e-moedas")
CAPAS_TESTE = [
    (_T, "TENSION mood, red and black. A giant old balance scale: on the LEFT plate a heavy credit card pulling it down, on the RIGHT plate a "
         "small green piggy bank; Tiao (mustard polo) stands next to the scale pointing at it, serious. Leave the top third empty for the "
         "title text.", "balanca-da-taxa"),
    (_T, "Elegant building lobby at dawn, cold blue light. A rich man in a wrinkled grey suit leans over the reception counter, begging; "
         "behind the counter Tiao (mustard polo) crosses his arms, calm. Leave the top third empty for the title text.", "rico-no-balcao"),
    (_T, "MONEY mood, green and gold. Close portrait: Tiao (mustard polo) holding a credit card bill with one number circled in red pen, "
         "a small confident smile. Leave the top third empty for the title text.", "fatura-circulada"),
]
DESC = ("Terça-feira, seis da manhã: o homem mais rico do prédio, o do carro importado, parou no balcão da portaria e pediu R$ 30 mil "
        "emprestados ao Tião, a 4% ao mês. O Tião disse não. E explica por quê.\n\n"
        "Neste vídeo: o que o Banco Central decidiu em novembro (a taxa básica mantida em 13,75% ao ano, ata da 282.ª reunião do Copom), "
        "por que juro é preço e tem dois lados, o rotativo do cartão (entre 428% e 440,5% ao ano, dados do Banco Central), o Gilmar e a "
        "Rose (o mesmo salário, R$ 75 contra R$ 480 por mês), o Seu Lourival que começa aos 55, o Tesouro Renda+ (Portal do Investidor) e "
        "a ordem em cinco degraus para atravessar 2027 do lado certo da taxa. Não é recomendação de investimento.")
TAGS = ["crise de 2027", "juros altos", "taxa Selic", "Copom", "rotativo do cartão", "dívida no cartão", "reserva de emergência",
        "Tesouro Renda+", "aposentadoria depois dos 50", "educação financeira", "Tião Poupador", "Tião Conversa"]
PERGUNTA = "Qual é a taxa ao mês da sua dívida mais cara? De que lado da taxa você ficou?"
GIF = "foto"
PLAYLIST = "tiao-conversa"
