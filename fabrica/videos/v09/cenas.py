# Cenas do video 09 MODELADO (longo so motion: O Bairro Soube Que o Tiao Tem Dinheiro). Roteiro: roteiros/09-o-bairro-soube.md.
# 01/12/2026: modelo Dark Ledger «POV: You Became Richer Than Your Friends, Then Things Got Weird», 23,7x (ficha 09-preparo.md).
# Fatos: fabrica/biblia.md (o saldo do Tiao, R$ 44 mil, nasce aqui). A turma entra por codigo sobre fundos VAZIOS: os da rua
# (v05), a portaria (v08) e os novos deste video, gerados de graca na Cloudflare (IMG "cf").
# Pecas novas: o boato que cresce (a linha 44 mil > quase 100 mil > meio milhao) e o tempo que voce aguenta (saldo / custo do mes).
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v08.cenas import IMG as _I8

VAZIO = (" Empty background plate for animation: NOBODY, no people, no faces, no silhouettes, no animals, no readable text, no signs, "
         "no logos. Leave the lower middle of the image clear, where cartoon characters will be placed later. Flat 2D cartoon style, "
         "warm colors, clean outlines.")
IMG = {"portaria": _I8["portaria"]}
IMG["mercadinho"] = ("cf", "", "Front of a small simple neighborhood grocery store in a colorful Brazilian residential street at 6:40 am, soft orange "
                     "sunrise light: open roll-up metal door, fruit crates and a small counter inside, a sidewalk in the lower third." + VAZIO)
IMG["balcao"] = ("cf", "", "Inside a small simple Brazilian neighborhood grocery store: a wooden counter with an old cash register, shelves with "
                 "rice, beans, cooking oil bottles and soap behind it, a hanging bare light bulb, morning light from the door." + VAZIO)
IMG["churrasco-flashback"] = ("cf", "", "A simple Brazilian house garage turned into a party space at night, twelve years ago, warm nostalgic sepia tones: "
                    "a brick barbecue grill with smoke, a long plastic table with plates and glasses, string lights, an open iron gate on "
                    "the left side." + VAZIO)
IMG["casinha-vazia"] = ("cf", "", "An empty small house for rent in a Brazilian neighborhood: a bright empty living room with a big window looking "
                        "at a small green backyard, clean white walls, wooden floor, afternoon sun rays on the floor." + VAZIO)
IMG["oficina"] = ("cf", "", "A small simple car repair garage in a Brazilian neighborhood: a small old white boxy 2001 sedan with rust spots "
                  "on the body and orange headlights, hood open, tools on the wall, an oil-stained floor." + VAZIO)
IMG["rua-tiao"] = ("cf", "", "A colorful Brazilian residential street on a sunny Sunday morning: small one-story houses painted pink, green, "
                   "yellow and blue with clay tile roofs and coconut palms; in front of a small simple house on the left, a small old "
                   "white boxy 2001 sedan with rust spots and orange headlights, wet and shiny, a bucket with soapy water beside it." + VAZIO)
IMG["casa-amarela"] = ("cf", "", "A two-story yellow house with a garage in a colorful Brazilian residential street, late afternoon: a shiny "
                       "black double-cab pickup truck parked in the open garage, a small front gate." + VAZIO)
IMG["cida-janela"] = ("cf", "", "The front of a very small old one-story house with a light blue wall in a Brazilian street at dusk: one open "
                      "window with lace curtains and a warm light inside, a small potted plant on the sill, a narrow sidewalk." + VAZIO)
IMG["cida-quarto"] = ("cf", "", "A simple tidy bedroom of an elderly Brazilian lady: a single bed with a crocheted blanket, a small bedside "
                      "table with a glass of water and a bowl of soup, a white plastic chair beside the bed, a window with lace curtains, "
                      "soft afternoon light." + VAZIO)
IMG["agencia"] = ("cf", "", "Inside a modern bank branch in a Brazilian city: a glass wall of a private manager office with the door "
                  "slightly open, a desk with a computer and two chairs inside, polished floor, cool blue light." + VAZIO)
IMG["sala-vazia"] = IMG["casinha-vazia"]

_T = "tiao-ficha-oficial.jpg"
_RUA = "tiao-ficha-oficial.jpg + lourival-ficha.jpg + sandra-referencia.jpg + jessica-ficha.jpg"
TITULO = "O Bairro Soube Que o Tião Tem Dinheiro. Aí Ficou Estranho"
MODELO = {"id": "-119WfociZs", "canal": "@darkledger13", "vezes": 23.7}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
VINHETA = 4  # a vinheta entra depois da fala 4 («Vamos começar?»)
REELS_DE = 1  # a fala 0 e o «No episódio anterior»
REELS_TOPO = "O porteiro tinha|*DINHEIRO* guardado...|e no dia seguinte|a rua *MUDOU*!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-02 18:00"
PUBLICA_TXT = "quarta, 02/12, às 18h (Brasília, 21h em Lisboa)"
PRAZO = "quarta, 02/12, até as 12h de Brasília (15h em Lisboa); o vídeo vai ao ar às 18h"
PRAZO_ISO = "2026-12-02T12:00:00-03:00"
CAPA_TEXTO = "VIROU SEU TIÃO"
CAPA_LETRAS = {"A": ("O BAIRRO DESCOBRIU", "DESCOBRIU", "amarelo"), "B": ("VIROU SEU TIÃO", "SEU", "amarelo"),
               "C": ("MEIO MILHÃO?", "MEIO MILHÃO", "vermelho"), "D": ("NINGUÉM SABIA", "NINGUÉM", "amarelo")}
# Modelagem: a capa A tem a MESMA composicao do modelo (ele no meio, de frente, cara seria; a turma em volta cochichando e olhando
# para ele; um celular aberto em primeiro plano, de frente para quem ve).
CAPA = (_RUA, "Flat 2D cartoon, warm morning light, a colorful Brazilian street. CENTER, big, facing the viewer: Tiao (short chubby man, "
              "mustard polo shirt, thin mustache, yellow carpenter pencil in the pocket) with a serious, slightly annoyed face. AROUND him, "
              "close: on the left a bald older shopkeeper with a mustache and an apron (Seu Lourival) smiling too much with his hand out, "
              "on the right a woman (Sandra) whispering into another young woman's ear (Jessica), both staring at Tiao. In the FOREGROUND, "
              "bottom center, a smartphone lying face up showing a banking app with a big green number R$ 44.000. Leave the TOP third "
              "empty for the title text.", "rua-cochichando")
CAPAS_TESTE = [
    (_RUA, "TENSION mood, orange and dark blue. Tiao in the middle of a narrow street, carrying a white chipped enamel mug, and from every "
           "house window and gate around him neighbors lean out to look at him, eyes wide, pointing and whispering. Leave the top third "
           "empty for the title text.", "janelas"),
    (_T, "MONEY mood, red and gold. A game of telephone: a row of cartoon speech bubbles going from left to right, each one bigger than "
         "the last, the first one small and the last one huge and red; at the right, Tiao facing the camera with his hand on his forehead, "
         "unbelieving. NO letters, NO numbers inside the bubbles. Leave the top third empty for the title text.", "boato"),
    (_T, "SECRET mood, warm night light. Tiao alone on the red and white striped porch chair of his small porch at night, holding his "
         "phone close to his chest, looking sideways at the street with a small worried smile, as if hiding something; behind, out of "
         "focus, neighbors' silhouettes in lit windows. Leave the top third empty for the title text.", "segredo"),
]
DESC = ("Durante doze anos o Tião foi o da caneca lascada, o que ficou para trás. Até que o Marcos viu o saldo dele por dois segundos "
        "numa tela de celular, e o número saiu andando pela rua: 44 mil viraram quase 100 mil no portão e meio milhão no mercadinho.\n\n"
        "Neste vídeo o Tião conta o que acontece com a rua inteira quando descobrem que o porteiro tem dinheiro guardado: quem oferece "
        "fiado, quem pede emprestado, quem passa a usar você de régua, e o golpe que chega junto com o boato. Com dois estudos que "
        "mediram o que os vizinhos fazem quando alguém da rua tem dinheiro (Holanda, 2011, e Canadá, 2020), o livro O Milionário Mora "
        "ao Lado, a Lei do sigilo bancário e o Mecanismo Especial de Devolução do Pix. E a conta que importa nessa história toda: "
        "quanto tempo você aguenta se o seu salário parar amanhã.")
TAGS = ["o milionário mora ao lado", "riqueza silenciosa", "quanto tempo você aguenta sem salário", "reserva de emergência",
        "vizinho sabe quanto você tem", "pedir dinheiro emprestado", "golpe do pix", "sigilo bancário", "educação financeira",
        "finanças pessoais", "Tião Poupador"]
PERGUNTA = "Quantos meses você aguenta se o seu salário parar amanhã? (o que você tem guardado dividido pelo custo do seu mês)"
CAP_NOMES = {"No episódio anterior": "No episódio anterior", "Abertura (é um Reels: entende-se sozinha)": "Seu Tião",
             "Doze anos na ponta da foto": "Doze anos na ponta da foto", "Os anos em que parece que você errou": "Os anos em que parece que você errou",
             "O que o Seu Lourival queria": "O que o Seu Lourival queria", "O que a rua faz quando alguém tem dinheiro": "O que a rua faz",
             "O primo e a ligação": "O primo e a ligação", "O muro": "O muro", "O que o dinheiro guardado compra": "O que o dinheiro compra",
             "A calçada": "A calçada", "O próximo": "O gerente"}
FORTES = {"lourival", "rafa", "valéria", "sandra", "marcos", "cida", "boato", "milhão", "saldo", "senhor", "aguenta", "décimo", "lei", "livro"}
GIF = "foto"

CLIMA = {0: "drama", 1: "alerta", 4: "curiosa", 5: "calma", 7: "reflexiva", 10: "virada", 12: "reflexiva", 14: "calma", 15: "curiosa",
         16: "tensao", 17: "humor", 19: "tensao", 21: "curiosa", 23: "tensao", 25: "drama", 27: "tensao", 29: "calma", 30: "tensao",
         32: "reflexiva", 34: "drama", 35: "calma", 38: "virada", 39: "drama", 41: "virada", 43: "humor", 44: "calma", 46: "reflexiva",
         47: "curiosa", 49: "gancho"}
AMB = [("passaros", 1, "^", 14, 0.2), ("coracao", 2, "meio milhão", 7, 0.35), ("grilos", 8, "^", 14, 0.18), ("passaros", 16, "^", 12, 0.2),
       ("grilos", 25, "^", 20, 0.2), ("coracao", 27, "Uma voz educada", 12, 0.45), ("passaros", 30, "^", 14, 0.2),
       ("coracao", 39, "quanto tempo você aguentava", 8, 0.35), ("grilos", 39, "^", 20, 0.18), ("passaros", 44, "^", 12, 0.2)]

# ---------- as pecas que se repetem ----------
def C_(fundo, gente=(), baloes=(), **kw): return {"k": "turma", "fundo": fundo, "gente": list(gente), "baloes": list(baloes), **{"zoom": [1.0, 1.06], **kw}}
F5 = "banco:cenarios/v05/"
def rua_t(gente=(), baloes=(), **kw): return C_("rua-tiao", gente, baloes, **kw)
DIR = dict(x=760, y=40, larg=1080, rabo=(1180, 470))    # balao de quem esta a direita
ESQ = dict(x=110, y=40, larg=1080, rabo=(640, 470))     # balao de quem esta a esquerda
def um(fundo, pid, pose, texto=None, g1=None, g2=None, x=700, **kw):
    """um da turma de perto num fundo, com balao so quando a fala dele e dita"""
    lado = ESQ if x < 960 else DIR
    return C_(fundo, [GE(pid, (pose, None), x=x)], [B(texto, 0, g1, g2, **lado)] if texto else [], **kw)
def tiao_em(fundo, pose, x=1300, **kw): return C_(fundo, [TI((pose, None), x=x)], **kw)
BOATO = ["44 mil", "quase 100 mil", "meio milhão"]
def boato(i): return li(BOATO, i, "O número que o Marcos viu, de portão em portão")

L = {
 # 0. No episodio anterior
 0: [("^", "M", um("portaria", "marcos", "P06")), ("trezentos reais", "M", nu(300, "Agendados todo dia 5", cor=VERDE, emoji="📅")),
     ("A Valéria pediu", "M", um(F5 + "ponto-perto.jpg", "valeria", "P09")), ("deixou um bilhete", "M", fr("*Dá tempo?*", "o bilhete sem nome embaixo do portão")),
     ("Abri o aplicativo", "M", cel("Banco", [("Saldo", "R$ 44.000,00", True)], [0])), ("O Marcos viu", "M", um("portaria", "marcos", "P02")),
     ("uma semana depois", "M", fr("*Uma semana* depois"))],
 # 1. Abertura (Reels)
 1: [("^", "M", C_("mercadinho")), ("O Seu Lourival", "M", C_("mercadinho", [P("lourival", 1500, 960, 600, ("R1", None), anda={"de": 500, "g": "veio atravessando", "dur": 3.0})])),
     ("Em doze anos", "M", um("mercadinho", "lourival", "P04")),
     ("Seu Tião!", "M", um("mercadinho", "lourival", "P02", "Seu Tião! O senhor agora tem conta aberta lá na loja. Leva o que quiser e paga quando puder.", "Seu Tião", "puder"))],
 2: [("^", "M", tiao_em("mercadinho", "P05")), ("dois segundos", "M", cel("Banco", [("Saldo", "R$ 44.000,00", True)], [0])),
     ("No portão da Sandra", "M", um("casa-amarela", "sandra", "P03", x=700)), ("a Jéssica", "M", um(F5 + "ponto.jpg", "jessica", "P03", x=1300)),
     ("E no ônibus", "M", fr("É verdade que o porteiro daquela rua tem *meio milhão* no banco?", "a moça do ônibus, que eu nunca tinha visto"))],
 3: [("^", "M", nu(500000, "O que a rua diz que eu tenho", cor=VERM, emoji="😱")), ("O Marcos viu", "M", boato(0)), ("engordou", "M", boato(2)),
     ("três coisas", "M", ic([("🏘️", "o que a rua faz quando alguém tem dinheiro", False, "O que acontece"), ("🤐", "por que contar é mais difícil que esconder", False, "Por que contar"),
                              ("⏳", "quanto tempo você aguenta sem salário", False, "quanto tempo")], "Até o fim, 3 coisas"))],
 4: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P10", x=960)), ("puxa a cadeira", "M", dom_larga())],
 # 2. Doze anos na ponta da foto
 5: [("^", "M", dom_perto([TI(("P08", None), x=960)]))],
 6: [("^", "M", tiao_em("portaria", "P06", x=960)), ("domingo de manhã", "M", rua_t([TI(("P07", None), x=1300)])),
     ("só pega no tranco", "M", rua_t([TI(("P11", None), x=1300)])), ("Para a rua", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P03", x=960))],
 7: [("^", "M", fr("*Doze anos* antes")), ("primeiro churrasco", "M", C_("churrasco-flashback")),
     ("O Marcos assava", "M", C_("churrasco-flashback", [GE("marcos", ("P01", None), x=600), GE("sandra", ("P08", None), x=1350)])),
     ("Eu fiquei na ponta", "M", C_("churrasco-flashback", [GE("marcos", ("P01", None), x=900), GE("sandra", ("P08", None), x=1300), P("tiao", 260, 960, 600, ("R1", None))])),
     ("na ponta da foto", "M", fr("Doze anos *na ponta da foto*"))],
 8: [("^", "M", um("churrasco-flashback", "lourival", "P01", "Me diz uma coisa. Se o salário de vocês parasse amanhã, quanto tempo vocês aguentavam?", "Me diz", "aguentavam")),
     ("O Marcos nem pensou", "M", um("churrasco-flashback", "marcos", "P01", "Uns meses, fácil.", "Uns meses", "fácil", x=1300)),
     ("três semanas", "M", C_("churrasco-flashback", [GE("marcos", ("P01", None), x=600), GE("sandra", ("P01", None), x=1350)]))],
 9: [("^", "M", fr("*Quanto tempo* você aguenta?")), ("Eu somei de cabeça", "M", ic([("🏠", "o aluguel", False, "o aluguel"), ("🚌", "a passagem", False, "a passagem"),
                                                                                        ("🛒", "o mercado", False, "o mercado"), ("🐷", "o guardado: nada", True, "o que eu tinha")], "A minha conta, aos 18 anos")),
     ("nem uma semana", "M", fr("Nem *uma semana*", "o que eu aguentava aos 18 anos")),
     ("dei de ombros", "M", C_("churrasco-flashback", [P("tiao", 260, 960, 600, ("R1", None))])), ("Eu lembro dela", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P13", x=960))],
 10: [("^", "M", tiao_em(F5 + "ponto-perto.jpg", "P05", x=1300)), ("Todo dia de pagamento", "M", cel("Transferência agendada", [("Para: a conta que eu não vejo", "1/10 do salário", True), ("Quando", "todo dia de pagamento", True), ("Repetir", "sempre", True)], [0])),
      ("A cada aumento", "M", ba([("No começo", 160, AMAR), ("Hoje", 280, VERDE)], "O décimo, por mês")),
      ("todo dia cinco", "M", nu(280, "Todo dia 5", "um décimo dos R$ 2.800", cor=VERDE, emoji="📅"))],
 11: [("^", "M", fr("Estou guardando *um décimo* do salário.", "uma frase que não impressiona ninguém")),
      ("Por fora", "M", C_("churrasco-flashback", [P("tiao", 260, 960, 600, ("R1", None))])), ("Por dentro", "M", fr("Por fora, *na ponta*.", "Por dentro, a fila andando."))],
 # 3. Os anos em que parece que voce errou
 12: [("^", "M", C_("casa-amarela")), ("O Marcos trocou", "M", um("casa-amarela", "marcos", "P08")), ("A Sandra reformou", "M", um("casa-amarela", "sandra", "P08", x=1300)),
      ("A Valéria apareceu", "M", um(F5 + "rua-sem-carro.jpg", "valeria", "P07")), ("E eu?", "M", rua_t([TI(("P11", None), x=1300)])),
      ("renovei o aluguel", "M", fr("Renovei o *aluguel*.", "a minha grande notícia do ano"))],
 13: [("^", "M", C_("casinha-vazia")), ("E eu podia pagar", "M", tiao_em("casinha-vazia", "P05", x=1300)),
      ("querendo aquela casa", "M", C_("casinha-vazia", [TI(("P13", None), x=1300)], zoom=[1.0, 1.12])),
      ("as fotos da cozinha", "M", um("casa-amarela", "sandra", "P03")), ("eu fiquei na varanda", "M", noite_larga())],
 14: [("^", "M", C_("oficina")), ("oitocentos reais", "M", nu(800, "O conserto do carro velho", "do nada", cor=VERM, emoji="🔧")),
      ("Eu paguei com o dinheiro guardado", "M", tiao_em("oficina", "P06")), ("o Marcos comentou", "M", um("casa-amarela", "marcos", "P01", "via depois", "via", "depois")),
      ("duas manhãs", "M", ba([("Eu: do guardado", 800, VERDE), ("O Marcos: no cartão", 800, VERM)], "O mesmo problema"))],
 15: [("^", "M", ci("Thomas Stanley e William Danko", "1996", "livro «O Milionário Mora ao Lado»", "Quem tem dinheiro de verdade quase nunca compra carro zero, vive abaixo do que ganha e mora em bairro comum.")),
      ("quase nunca compra", "M", ic([("🚗", "quase nunca carro zero", False, "quase nunca compra"), ("📉", "vive abaixo do que ganha", False, "vive abaixo"),
                                      ("🏘️", "bairro comum", False, "mora em bairro")], "O que eles acharam")),
      ("Aparece no extrato", "M", fr("O dinheiro de verdade não aparece na rua.", "Aparece *no extrato*."))],
 # 4. O que o Seu Lourival queria
 16: [("^", "M", C_("mercadinho")), ("O Seu Lourival", "M", C_("mercadinho", [P("lourival", 1500, 960, 600, ("R1", None), anda={"de": 500, "g": "veio atravessando", "dur": 3.0})])),
      ("Seu Tião!", "M", um("mercadinho", "lourival", "P02", "Seu Tião! O senhor agora tem conta aberta lá na loja. Leva o que quiser e paga quando puder.", "Seu Tião", "puder")),
      ("me puxou pelo braço", "M", um("balcao", "lourival", "P04")),
      ("a loja e a casa", "M", um("balcao", "lourival", "P01", "Seu Tião, a loja e a casa estão meio misturadas este mês. Já que o senhor está bem, me empresta dez mil? Eu pago em doze vezes, palavra de homem.", "Seu Tião, a loja", "homem"))],
 17: [("^", "M", tiao_em("balcao", "P05")), ("No caixa", "M", ba([("No caixa", 7.9, VERDE), ("Na conta aberta", 9.9, VERM)], "O mesmo óleo de soja")),
      ("Dois reais a mais", "M", nu(2, "A mais, escondidos numa gentileza", cor=VERM, emoji="❌")), ("criou perna", "M", tiao_em("balcao", "P04", x=960))],
 18: [("^", "M", C_("balcao", [GE("lourival", ("P01", None), x=600), TI(("P03", None), x=1450)],
                     [B("Seu Lourival, se eu te empresto, eu deixo de ser vizinho e viro cobrador. E cobrador, nesta rua, ninguém chama para churrasco.", 1, "Seu Lourival", "churrasco", x=760, y=40, larg=1080, rabo=(1300, 470))])),
      ("Ele fechou a cara", "M", um("balcao", "lourival", "P04")), ("o meu tempo de senhor", "M", fr("*Uma semana*", "o meu tempo de senhor"))],
 19: [("^", "M", boato(0)), ("Contou para a Sandra", "M", um("casa-amarela", "marcos", "P05", "Até o porteiro tem dinheiro guardado, e nós?", "Até o porteiro", "nós")),
      ("No portão", "M", boato(1)), ("No mercadinho", "M", boato(2)), ("Seu Tião", "M", tiao_em("mercadinho", "P05", x=960))],
 20: [("^", "M", tiao_em(F5 + "ponto.jpg", "P10", x=1300)), ("não é tudo isso", "M", fr("«Não é tudo isso.»", "e alguém entendia: *então é quanto?*")),
      ("eu parei de confirmar", "M", ic([("✅", "confirmar", True, "confirmar"), ("❌", "desmentir", True, "desmentir")], "Naquela semana, nenhum dos dois")),
      ("Quem pergunta o seu saldo", "M", fr("Quem pergunta o seu saldo na calçada", "quer saber *o que pode pedir*."))],
 # 5. O que a rua faz quando alguem tem dinheiro
 21: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P14", x=960)),
      ("Na Holanda", "M", ci("Kuhn, Kooreman, Soetevent e Kapteyn", "2011", "American Economic Review", "Quem mora ao lado de quem ganhou na loteria do código postal passou a gastar bem mais com carro.")),
      ("passou a gastar bem mais com carro", "M", ba([("Vizinhos de quem ganhou", 2, VERM), ("Os outros", 1, AMAR)], "Gasto com carro", fmt="int"))],
 22: [("^", "M", ci("Agarwal, Mikhed e Scholnick", "2020", "Review of Financial Studies", "Quanto maior o prêmio de um vizinho, mais os outros vizinhos pegam empréstimo e vão à falência.")),
      ("Quanto maior o prêmio", "M", ic([("🎟️", "o prêmio do vizinho sobe", False, "Quanto maior"), ("💳", "os outros pegam empréstimo", False, "pegavam empréstimo"),
                                        ("📉", "e vão à falência", False, "iam à falência")], "No Canadá")),
      ("as coisas que aparecem", "M", ic([("🏠", "casa", False, "casa e"), ("🚗", "carro", False, "e carro")], "O que crescia: o que aparece"))],
 23: [("^", "M", fr("O vizinho não fica mais rico.", "Fica *mais endividado*, tentando acompanhar.")),
      ("a Sandra", "M", um("casa-amarela", "sandra", "P05", "Se até o porteiro pode, por que a gente não pode?", "Se até", "pode")),
      ("E a briga", "M", um("casa-amarela", "marcos", "P07", x=1300))],
 24: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P06", x=960)), ("deixa o seu like", "M", {"k": "botao", "tipo": "like", "texto": "Deixa o like"}),
      ("O pior vem", "M", noite_larga())],
 # 6. O primo e a ligacao
 25: [("^", "M", noite_larga([P("rafa", 1450, 985, 560, ("R1", None), anda={"de": -250, "g": "apareceu", "dur": 3.0})])),
      ("Sentou no degrau", "M", noite_perto([GE("rafa", ("P04", None), x=700)])),
      ("tinha mês bom", "M", ba([("Mês bom", 4800, VERDE), ("Mês ruim", 2100, VERM)], "O Rafa, motorista de aplicativo")),
      ("duas semanas atrasado", "M", fr("O aluguel do carro: *duas semanas* atrasado")), ("Ele não pediu nada", "M", noite_perto([GE("rafa", ("P04", None), x=700)]))],
 26: [("^", "M", cel("Pix", [("Para: Rafa", "pronto", True), ("Botão", "Transferir", False)], [1])),
      ("deixava de ser primo", "M", fr("Um favor que ele *nunca* ia conseguir pagar.")),
      ("Que aperto, primo", "M", noite_perto([GE("rafa", ("P04", None), x=650), TI(("P13", None), x=1400)], [B("Que aperto, primo. Eu estou aqui.", 1, "Que aperto", "aqui", **DIR)]))],
 27: [("^", "M", um("cida-janela", "cida", "P04")), ("Uma voz educada", "M", cel("Ligação", [("Central de segurança", "chamando", False)], [0])),
      ("O seu vizinho", "M", um("cida-janela", "cida", "P03", "O seu vizinho, o Seu Tião, pediu para a senhora ajudar numa transferência urgente.", "O seu vizinho", "urgente")),
      ("A voz sabia o meu nome", "M", boato(2))],
 28: [("^", "M", C_("cida-janela", [GE("cida", ("P04", None), x=650), TI(("P07", None), x=1400)])),
      ("Lei Complementar", "M", ci("Lei Complementar 105", "2001", "site da Presidência da República", "As instituições financeiras conservarão sigilo em suas operações ativas e passivas e serviços prestados.")),
      ("pena de um a quatro anos", "M", nu(4, "Até 4 anos de reclusão", "para quem quebra o sigilo fora da lei", cor=VERM, fmt="int", suf=" anos", emoji="⚖️")),
      ("O banco guarda o segredo", "M", fr("O banco guarda o segredo.", "O celular aberto *no degrau*, não."))],
 29: [("^", "M", ic([("📵", "ligação falando da sua conta: desliga", False, "desliga"), ("📞", "liga você para o número atrás do cartão", False, "liga você mesma")], "Da próxima vez")),
      ("Mecanismo Especial de Devolução", "M", ci("Banco Central", "2026", "guia oficial do Pix", "Mecanismo Especial de Devolução: o Pix de golpe pode ter acontecido há no máximo 80 dias.")),
      ("oitenta dias", "M", nu(80, "Prazo para pedir a devolução", "pelo seu próprio banco", cor=AMAR, fmt="int", suf=" dias", emoji="⏳"))],
 # 7. O muro
 30: [("^", "M", ponto([VE(("P13", None), x=600)], perto=True)),
      ("Doze anos você me deixou rir", "M", ponto([VE(("P04", None), x=600)], [B("Doze anos você me deixou rir da sua caneca na frente da rua inteira. Você tinha mais do que eu o tempo todo, e ficou quieto. Você gostava, não gostava?", 0, "Doze anos você", "gostava, não gostava", **ESQ)], perto=True))],
 31: [("^", "M", ponto([TI(("P13", None), x=960)])), ("nunca menti", "M", ic([("🤥", "nunca menti", False, "nunca menti"), ("🤐", "nunca corrigi", False, "nunca corrigi")], "Doze anos")),
      ("ser subestimado", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P10", x=960))],
 32: [("^", "M", fr("Doze anos sem fingir que era *rico*.", "E passei a fingir que era *pobre*.")),
      ("Quem esconde para ser subestimado", "M", fr("Quem esconde para ser subestimado", "também vive *para a plateia*.")),
      ("A Valéria me deve", "M", ponto([TI(("P13", None), x=960)], perto=True))],
 33: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P06", x=960)), ("se inscreve", "M", {"k": "botao", "tipo": "inscrever", "texto": "Se inscreve"})],
 # 8. O que o dinheiro guardado compra
 34: [("^", "M", C_("cida-janela")), ("o médico mandou", "M", um("cida-quarto", "cida", "P04")),
      ("não tinha ninguém", "M", C_("cida-janela", zoom=[1.0, 1.15]))],
 35: [("^", "M", C_("cida-quarto", [TI(("P15", None), x=1300)])), ("três dias sem salário", "M", nu(3, "Dias sem salário", "para ficar com a Dona Cida", cor=AMAR, fmt="int", suf=" dias", emoji="🪑")),
      ("poder ficar", "M", C_("cida-quarto", [GE("cida", ("P02", None), x=600), TI(("P15", None), x=1350)])),
      ("Era a cadeira", "M", fr("Não era o saldo.", "Era *a cadeira*."))],
 36: [("^", "M", ponto([TI(("P07", None), x=1400)], perto=True)),
      ("Valéria, eu devia", "M", ponto([VE(("P13", None), x=600), TI(("P13", None), x=1400)], [B("Valéria, eu devia ter corrigido a rua faz tempo, e fiquei quieto. Desculpa.", 1, "Valéria, eu", "Desculpa", **DIR)], perto=True)),
      ("Ela não respondeu", "M", ponto([VE(("P04", None), x=960)], perto=True))],
 37: [("^", "M", C_("cida-janela", [VE(("P09", None), x=1350)])), ("dando a sopa", "M", C_("cida-quarto", [GE("cida", ("P02", None), x=600), TI(("P15", None), x=1350)])),
      ("Ficou parada", "M", C_("cida-janela", [VE(("P14", None), x=1350)])), ("Para os dois", "M", fr("*Para os dois.*", "o bilhete no pote de sopa"))],
 38: [("^", "M", C_("cida-quarto", [TI(("P15", None), x=1300)])), ("chega de esconder", "M", fr("Chega de esconder *de quem eu gosto*.")),
      ("Pega o que você tem guardado", "M", fr("*O que você tem guardado* ÷ o custo do seu mês", "= quantos meses você aguenta")),
      ("Escreve aqui nos comentários", "M", fr("Quantos *meses* você aguenta?", "escreve nos comentários, sem dizer o saldo"))],
 # 9. A calcada
 39: [("^", "M", noite_larga([P("rafa", 1450, 985, 560, ("R1", None), anda={"de": -250, "g": "voltou", "dur": 3.0})])),
      ("a locadora", "M", fr("A locadora *tomou o carro*.")),
      ("Tião, se tudo parasse", "M", noite_perto([GE("rafa", ("P04", None), x=650)], [B("Tião, se tudo parasse amanhã, quanto tempo você aguentava?", 0, "Tião, se tudo", "aguentava", **ESQ)])),
      ("Eu? Duas semanas", "M", noite_perto([GE("rafa", ("P04", None), x=650)], [B("Eu? Duas semanas.", 0, "Eu", "semanas", **ESQ)]))],
 40: [("^", "M", noite_perto([TI(("P07", None), x=1400)])), ("abri o extrato", "M", cel("Extrato", [("Saldo", "R$ 44.000,00", True)], [0])),
      ("Uns vinte meses", "M", nu(20, "O meu tempo", "quase dois anos", cor=VERDE, fmt="int", suf=" meses", emoji="⏳")),
      ("Quarenta e quatro mil divididos", "M", fr("*R$ 44.000* ÷ R$ 2.240", "= quase *20 meses*"))],
 41: [("^", "M", noite_perto([GE("rafa", ("P03", None), x=650)], [B("Desde quando?", 0, "Desde quando", "quando", **ESQ)])),
      ("E não é meio milhão", "M", boato(0)), ("Caneca velha, bolso cheio", "M", foco(*CANECA_D))],
 42: [("^", "M", noite_perto([GE("rafa", ("P01", None), x=650), TI(("P17", None), x=1400)])),
      ("tiramos a média", "M", ba([("Mês bom", 4800, VERDE), ("Mês ruim", 2100, VERM), ("A média", 3450, AMAR)], "As contas do Rafa")),
      ("dividindo o aluguel", "M", ic([("🚗", "o carro dividido com um colega", False, "dividindo")], "O Rafa voltou a rodar")),
      ("cinquenta reais", "M", nu(50, "O primeiro décimo do Rafa", "no dia em que o aplicativo paga", cor=VERDE, emoji="🌱"))],
 43: [("^", "M", noite_larga([P("valeria", 1450, 985, 560, ("R1", None), anda={"de": -250, "g": "vinha chegando", "dur": 3.2, "oculos": True})])),
      ("Boa noite, Seu Tião", "M", noite_perto([VE(("P16", None), x=600)], [B("Boa noite, Seu Tião.", 0, "Boa noite", "Tião", **ESQ)])),
      ("Tião. Só Tião", "M", noite_perto([VE(("P02", None), x=600), TI(("P01", None), x=1400)], [B("Tião. Só Tião.", 1, "Tião. Só", "Tião", **DIR)])),
      ("A desculpa em voz alta", "M", noite_perto([TI(("P08", None), x=960)]))],
 44: [("^", "M", um("balcao", "lourival", "P04")),
      ("Não é meio milhão", "M", C_("balcao", [GE("lourival", ("P03", None), x=600), TI(("P07", None), x=1450)],
                                    [B("Não é meio milhão, Seu Lourival. São quarenta e quatro mil, juntados em doze anos.", 1, "Não é meio", "anos", x=760, y=40, larg=1080, rabo=(1300, 470))])),
      ("o bom-dia voltou", "M", um("mercadinho", "lourival", "P02"))],
 45: [("^", "M", C_("balcao", [GE("sandra", ("P06", None), x=600), GE("marcos", ("P05", None), x=1350)])),
      ("Doze anos para juntar", "M", um("balcao", "sandra", "P02", "Doze anos para juntar quarenta e quatro mil?", "Doze anos", "mil")),
      ("Com os nossos trezentos", "M", um("balcao", "marcos", "P05", "Com os nossos trezentos por mês, Sandra, e o aluguel de hoje, a gente chega lá antes.", "Com os nossos", "antes", x=1300)),
      ("ninguém falou de condomínio", "M", fr("Naquele dia, ninguém falou de *condomínio com piscina*."))],
 46: [("^", "M", rua_t()), ("O que fica", "M", fr("O olhar da rua passa.", "O que fica é *o tempo que você aguenta*."))],
 47: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P10", x=960))],
 48: [("^", "M", tiao_em(F5 + "varanda-domingo-perto.jpg", "P02", x=960)), ("FinMoovi", "V", "banco:FM:6-dashboard/dashboard__light-PT-BRL__horizontal.mp4")],
 # 10. O proximo
 49: [("^", "M", C_("portaria")), ("Seu Tião? Aqui é do seu banco", "M", cel("Ligação", [("Banco", "chamando", True)], [0])),
      ("Na terça, eu fui", "M", C_("agencia", zoom=[1.0, 1.15]))],
 50: [("^", "M", fr("Como o banco te trata", "em *cada saldo* da sua conta")), ("Clica agora", "M", C_("agencia", zoom=[1.0, 1.2]))],
}
