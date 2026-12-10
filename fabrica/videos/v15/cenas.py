# Cenas do video 15 MODELADO (Tiao Conversa: 6 Sinais de Que Voce Esta Ficando Rico (Mesmo Sem Perceber)).
# Roteiro: roteiros/15-seis-sinais.md. 10/12/2026: modelo O Investidor Sincero «6 Sinais de Que Voce Esta Mais Perto de Enriquecer
# do Que Imagina», 10,6x (ficha 15-preparo.md); o «5 Sinais» do Fala Barsi (31x) virou privado.
# O Tiao fala nas poses P1 a P4; as lembrancas saem da Manus; as nove chaves que acendem uma a uma e as contas sao motion.
# Parte 1 (antes da voz): capas, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v14.cenas import IMG as _I14, DAMIAO, FABIANO

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
IMG.update({k: _I9[k] for k in ("portaria",)})
IMG["loja-material"] = _I14["loja-material"]
IMG["dois-carros"] = ("cf", "", "Seen through the open door of a building materials store on a sunny Saturday: a shiny SILVER SUV parked next "
                      "to an old WHITE small van (2008, sun-faded paint, the back door tied with wire), dusty parking lot." + VAZIO)
IMG["quitinetes"] = ("cf", "", "A row of small simple but well-kept one-room brick houses (kitnets) on a plot at the back of a Brazilian "
                     "neighborhood, each with a small door and window, a clothesline with white clothes in the yard, sunny." + VAZIO)
IMG["sala-sindico"] = ("cf", "", "Early morning, a small office in an elegant apartment building: a desk with a folder and a pair of glasses, "
                       "a window with the city, a cork board with NO readable papers." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
IMG.update({
 "meta-balcao-tres":  ("meta", _T, "cf:loja-material"),
 "meta-chaves":       ("meta", _T, "cf:loja-material"),
 "meta-obra-domingo": ("meta", "nenhuma", "cf:quitinetes"),
 "meta-francisca":    ("meta", "nenhuma", "cf:quitinetes"),
 "meta-placa-mae":    ("meta", "nenhuma", "cf:quitinetes"),
 "meta-fabiano-pix":  ("meta", _T, "cf:loja-material"),
 "meta-sindico":      ("meta", _T, "cf:sala-sindico"),
})
PEDIDO = {
 "meta-balcao-tres": f"Saturday morning, a busy building materials store, cement bags to the ceiling. At the long counter, three men drink "
                     f"coffee from small plastic cups: {DAMIAO}, pouring coffee from a thermos; {FABIANO}, embarrassed and curious; and "
                     "Tiao (the man from the reference, mustard polo, flip-flops) listening with a half smile. No readable text.",
 "meta-chaves": f"Close view of a store counter: a big metal ring with NINE keys, each with a number painted in red nail polish, lying "
                f"next to three plastic coffee cups. {DAMIAO} laughs; {FABIANO} stares at the keys with his mouth open; Tiao (the man "
                "from the reference, mustard polo) smiles. No readable text except the small red numbers 1 to 9 on the keys.",
 "meta-obra-domingo": f"Sunday afternoon, warm nostalgic light, years ago: {DAMIAO} (younger, about 35, black stubble) lays bricks alone on "
                      "the wall of a small one-room house under construction, a wheelbarrow and a bucket of mortar beside him, two "
                      "finished small houses behind. No readable text.",
 "meta-francisca": "Late afternoon, many years ago, faded nostalgic light, a simple street in a poor Brazilian neighborhood: simple furniture "
                   "piled on the sidewalk (a mattress, a wardrobe, a basin of clothes); an old Black washerwoman in a headscarf sits on "
                   "a wooden chair in the middle of the street, tired and dignified; a young man of 19 (dark brown skin, thin, work "
                   "clothes) stands beside her with clenched fists. No readable text.",
 "meta-placa-mae": "A small, well-kept one-room brick house with a blue wooden door; on the door, the name DONA FRANCISCA hand-painted in "
                   "white letters; in the yard, a clothesline with white sheets moving in the wind; sunny morning. No people. "
                   "No other text.",
 "meta-fabiano-pix": f"Saturday morning, a building materials store. {FABIANO}, now relaxed, shows his phone screen to the clerk, paying at "
                     f"once; {DAMIAO}, puts a small empty keychain in Fabiano's hand, smiling. Tiao (the man from the reference, mustard "
                     "polo) watches holding a can of paint. Through the door, a silver SUV with a paper sign on the back window. "
                     "No readable text.",
 "meta-sindico": "7 a.m., a small office of an elegant apartment building. Tiao (the man from the reference, in his doorman uniform) "
                 "stands in front of the desk and places a clear plastic folder with one printed sheet on it. Behind the desk, the "
                 "building manager (Brazilian man about 60, white hair, a beige cardigan) slowly takes off his glasses, shocked. "
                 "No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "6 Sinais de Que Você Está Ficando Rico (Mesmo Sem Perceber)"
MODELO = {"id": "KWFIcb8LPNM", "canal": "@OInvestidorSincero", "vezes": 10.6}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "NINGUÉM PERCEBEU"
CAPA_LETRAS = {"A": ("NINGUÉM PERCEBEU", "NINGUÉM", "amarelo"), "B": ("6 SINAIS DE QUE VOCÊ ESTÁ FICANDO RICO", "6 SINAIS", "amarelo"),
               "C": ("9 CHAVES NA CINTURA", "9 CHAVES", "verde"), "D": ("PARECE RICO? TÁ DEVENDO", "TÁ DEVENDO", "vermelho")}
VINHETA = 3  # a vinheta entra depois da fala 3 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "Cartão *RECUSADO*|na SUV, e o pedreiro|pagou *R$ 27 MIL*|no Pix!"
REELS_EMOJI = "1f62e"
PUBLICA = "2026-12-25 10:00"
PUBLICA_TXT = "sexta, 25/12, às 10h (Brasília, 13h em Lisboa)"
PRAZO = "quarta, 23/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-23T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a ESQUERDA, gente em volta de uma SUV com laco vermelho, admirando; a DIREITA,
# grande, o pedreiro empurrando um carrinho de tijolos para dentro de um portao velho, onde se ve a obra dele; o texto em cima a esquerda).
CAPA = ("nenhuma", f"Flat 2D cartoon, a simple Brazilian street on a sunny late afternoon, electric poles and wires. LEFT: a group of "
        "neighbors taking photos with their phones around a shiny SILVER SUV with a big RED BOW on the hood. RIGHT, big: "
        f"{DAMIAO}, pushing a wheelbarrow full of bricks through a rusty old gate, behind it a row of small new brick houses being "
        "built, the ring of keys shining on his belt, calm half smile. Leave the TOP-LEFT area empty (sky) for the title text.",
        "suv-e-carrinho")
CAPAS_TESTE = [
    (_T, "MONEY mood, green and gold. A big metal ring with NINE keys, each with a red number, held up in the foreground; behind it Tiao "
         "(mustard polo) smiling with a white chipped mug. Leave the top third empty for the title text.", "nove-chaves"),
    (_T, f"Contrast scene in a building materials store: on the left {FABIANO}, sweating, with a credit card that the machine refused "
         f"(a red X on the machine screen); on the right {DAMIAO}, calm, showing his phone screen with a green check. Tiao (mustard polo) "
         "between them, surprised. Leave the top third empty for the title text.", "cartao-e-pix"),
    (_T, "TENSION mood, red and dark. Tiao (mustard polo) points at the viewer with a serious face; behind him a shiny SUV with a "
         "'for sale' paper on the back window. Leave the top third empty for the title text.", "suv-a-venda"),
]
DESC = ("Sábado, oito e meia, na loja de material do bairro: o homem da SUV teve o cartão recusado e parcelou o piso do banheiro em "
        "12 vezes. Atrás dele, o pedreiro de botina pagou R$ 27.400 no Pix, à vista. E tinha nove chaves penduradas na cintura.\n\n"
        "Neste vídeo: os seis sinais de que você está ficando rico, mesmo sem perceber, cada um com uma pergunta de sim ou não para você "
        "tirar a sua nota de 0 a 6. Com o Mapa da Inadimplência da Serasa (83,3 milhões de inadimplentes em abril de 2026), o livro "
        "«O Milionário Mora ao Lado» (Stanley e Danko, 1996) e a conta da parcela investida. Não é recomendação de investimento.")
TAGS = ["sinais de que você está ficando rico", "como ficar rico", "sinais de riqueza", "ficar rico ganhando pouco", "reserva de emergência",
        "educação financeira", "finanças pessoais", "renda passiva", "padrão de vida", "Tião Poupador", "Tião Conversa", "dinheiro guardado"]
PERGUNTA = "Qual foi a sua nota, de 0 a 6? Conta só o número."
GIF = "foto"
PLAYLIST = "tiao-conversa"
