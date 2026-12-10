# Cenas do video 22 MODELADO (longo com imagens: Como as Lojas de Departamento Ganham Dinheiro (Nao E a Roupa)).
# Roteiro: roteiros/22-lojas-de-departamento.md. 10/12/2026: modelo Dinheiro Descomplicado «Como Resorts All-Inclusive Ganham
# Dinheiro», 1,52 milhao de views, 34,9x (ficha 22-preparo.md).
# As cenas com gente e as capas saem da Manus (com as fichas); os fundos vazios da Cloudflare gratis (IMG "cf").
# O papel do cartao (as letras miudas que crescem linha a linha), a regua de um ano (tarifa e protecao somando contra os R$ 60), a
# placa do primeiro corte com as 17 tesouras e as quatro dicas sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v16.cenas import SINDICO

IMG = {k: _I9[k] for k in ("rua-tiao",)}
IMG["loja-caixa"] = ("cf", "", "Night, the checkout area of a big department store inside a Brazilian shopping mall: a long white counter "
                     "with card machines, bright white lights, racks of colorful clothes behind, promotional signs with NO readable "
                     "text." + VAZIO)
IMG["loja-corredor"] = ("cf", "", "Night, a wide aisle of a big department store in a shopping mall: long rows of clothing racks, "
                        "mannequins, big red sale signs with NO readable text, a shiny floor." + VAZIO)
IMG["barbearia"] = ("cf", "", "Late afternoon, a small old corner barbershop in a simple Brazilian neighborhood: one vintage barber chair, "
                    "a big mirror, scissors and combs on a shelf, a handwritten paper sign on the wall with NO readable text." + VAZIO)
IMG["onibus-viagem"] = ("cf", "", "Night, inside a long-distance bus in Brazil: reclining seats, small reading lights, dark countryside "
                        "through the window." + VAZIO)
IMG["praca-alimentacao"] = ("cf", "", "Night, the food court of a Brazilian shopping mall: plastic tables and chairs, food counters with "
                            "BLANK signs, warm lights, almost empty." + VAZIO)
IMG["portaria-balcao"] = ("cf", "", "Early morning, the lobby of an elegant apartment building in a Brazilian city center: a porter's desk "
                          "of dark wood with a small old calculator, a landline phone and a thermos of coffee, a glass door to the "
                          "street, marble floor." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
_J = "jessica-ficha.jpg"
_JT = "jessica-ficha.jpg + tiao-ficha-oficial.jpg"
SIMONE = ("Simone, the cashier: Brazilian woman about 38, brown skin, black hair in a ponytail, a plain store uniform polo shirt with a "
          "name badge with NO readable text")
NONATO = ("Seu Nonato, the barber: Brazilian man about 60, dark skin, grey moustache, a white barber apron")
IMG.update({
 "meta-caixa-domingo":     ("meta", _J,  "cf:loja-caixa"),
 "meta-onibus-responde":   ("meta", _T,  "cf:onibus-viagem"),
 "meta-jessica-brava":     ("meta", _J,  "cf:loja-corredor"),
 "meta-barbearia":         ("meta", "nenhuma", "cf:barbearia"),
 "meta-nonato-ri":         ("meta", _T,  "cf:barbearia"),
 "meta-segunda-caixa":     ("meta", _JT, "cf:loja-caixa"),
 "meta-senhora-fatura":    ("meta", _JT, "cf:loja-corredor"),
 "meta-leilao":            ("meta", "nenhuma", "cf:praca-alimentacao"),
 "meta-papel-balcao":      ("meta", _JT, "cf:loja-caixa"),
 "meta-simone-folha":      ("meta", _T,  "cf:loja-caixa"),
 "meta-praca":             ("meta", _JT, "cf:praca-alimentacao"),
 "meta-simone-baixinho":   ("meta", _JT, "cf:loja-caixa"),
 "meta-jessica-comprovante": ("meta", _J, "cf:loja-corredor"),
 "meta-devolve":           ("meta", _J,  "cf:loja-caixa"),
 "meta-aurelio-portaria":  ("meta", _T,  "cf:portaria-balcao"),
})
PEDIDO = {
 "meta-caixa-domingo": f"Sunday night at the checkout counter of a big department store. Jessica (the young woman from the reference) "
                       f"holds a colorful printed blouse, tempted and smiling; across the counter, {SIMONE}, smiles and slides a form "
                       "toward her. A queue of shoppers behind. No readable text.",
 "meta-onibus-responde": "Night inside a long-distance bus. Tiao (the man from the reference) holds a handmade wooden box on his lap and "
                         "types on his phone, serious. The screen is NOT visible. No readable text.",
 "meta-jessica-brava": "Night in a shopping mall corridor, outside a department store. Jessica (the young woman from the reference) "
                       "stands with her arms crossed, annoyed, her phone in one hand. No readable text.",
 "meta-barbearia": f"Late afternoon in a small old corner barbershop. {NONATO}, cuts the hair of a young man in the barber chair, "
                   "focused and calm; a handwritten paper sign on the wall with NO readable text.",
 "meta-nonato-ri": f"A small old corner barbershop. {NONATO}, laughs with the scissors in his hand; Tiao (the man from the reference) "
                   "stands at the door, smiling. No readable text.",
 "meta-segunda-caixa": f"Monday night at the checkout counter of a department store. {SIMONE}, offers a form to another customer; "
                       "Jessica (the young woman from the first reference) and Tiao (the man from the second reference) watch from the "
                       "side, Jessica with arms crossed. No readable text.",
 "meta-senhora-fatura": "Night in a wide department store aisle. Tiao (the man from the second reference) and Jessica (the young woman "
                        "from the first reference) walk side by side between clothing racks; in a queue nearby, an old lady holds a "
                        "printed store bill. No readable text.",
 "meta-leilao": "FLASHBACK in slightly faded colors, a university room with a small auction: a table with basketball game tickets, "
                "several students raising numbered paddles, one excited. No readable text.",
 "meta-papel-balcao": "At a department store counter. Tiao (the man from the second reference) points at his phone screen while Jessica "
                      "(the young woman from the first reference) leans in, surprised. The screen is NOT visible. No readable text.",
 "meta-simone-folha": f"At a department store checkout. {SIMONE}, embarrassed, talks into a handheld radio and hands a printed sheet "
                      "across the counter to Tiao (the man from the reference). No readable text.",
 "meta-praca": "Night in a shopping mall food court. Tiao (the man from the second reference) and Jessica (the young woman from the first "
               "reference) sit at a plastic table, she holds a folded paper and asks something, he explains calmly. No readable text.",
 "meta-simone-baixinho": f"Late night, an almost empty department store checkout. {SIMONE}, takes off her name badge and leans over the "
                         "counter, speaking quietly to Jessica (the young woman from the first reference) and Tiao (the man from the "
                         "second reference). No readable text.",
 "meta-jessica-comprovante": "A department store aisle. Jessica (the young woman from the reference) looks at her phone, pale and "
                             "shocked, one hand on her mouth. The screen is NOT visible. No readable text.",
 "meta-devolve": f"A department store checkout. Jessica (the young woman from the reference) hands back a blank unsigned form with a "
                 f"shy smile, the colorful blouse left on a rack beside her; {SIMONE}, smiles sideways. No readable text.",
 "meta-aurelio-portaria": f"Early morning in the lobby of an elegant building. {SINDICO}, puts his phone on the porter's desk, worried; "
                          "Tiao (the man from the reference), behind the desk with a mug of coffee, looks up, surprised. The screen is "
                          "NOT visible. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "Como as Lojas de Departamento Ganham Dinheiro (Não É a Roupa)"
MODELO = {"id": "CyPWw8odf7Q", "canal": "@dinheirodescomplicadooficial", "vezes": 34.9}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "O DESCONTO SAI CARO"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("O DESCONTO SAI CARO", "SAI CARO", "amarelo"), "B": ("ECONOMIZOU 60, PAGOU 175", "PAGOU 175", "vermelho"),
               "C": ("NÃO ASSINA ESSE CARTÃO", "NÃO ASSINA", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "*40% DE DESCONTO*|se fizer o|*CARTÃO DA LOJA*.|Olha a conta!"
REELS_EMOJI = "1f633"
PUBLICA = "2027-01-03 17:00"
PUBLICA_TXT = "domingo, 03/01, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "sexta, 01/01 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2027-01-01T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a DIREITA, atras do balcao, a pessoa da casa trabalhando; a ESQUERDA, debrucadas
# no balcao, clientes animadas e confiantes; setas vermelhas apontando para os pontos do lucro; o titulo grande em cima).
CAPA = (_JT, "Flat 2D cartoon, bright department store checkout with colorful clothes racks behind. LEFT: Jessica (the young woman from "
             "the first reference) and two other happy young women lean on the counter, excited, holding a colorful blouse with a big "
             "price tag that shows only 40%. RIGHT, standing at the end of the counter: Tiao (the man from the second reference) holds up a long paper "
             "form and points at it, serious. Three thick red arrows point at the price tag, the form and a card machine. Leave the TOP "
             "area empty for the title text.", "balcao-e-setas")
CAPAS_TESTE = [
    (_J, "DRAMA mood, close-up: Jessica (the young woman from the reference) at a store counter, a pen in her hand above a long form, "
         "hesitating, a colorful blouse beside her, a red glow behind. Leave the top third empty for the title text.", "caneta-no-ar"),
    (_T, "Alert mood, a dark background with a red glow: Tiao (the man from the reference) holds up a store credit card in one hand and a "
         "long curling receipt in the other, frowning. Leave the top third empty for the title text.", "cartao-e-recibo"),
]
DESC = ("Domingo, nove e meia da noite, no caixa de uma loja de departamento: «faz o cartão da loja e a blusa sai por noventa». "
        "Quarenta por cento de desconto. Como a loja ganha dinheiro dando desconto? Não é a roupa.\n\n"
        "Neste vídeo: o primeiro corte de graça do barbeiro e a média que paga tudo, por que a gente gasta mais com cartão (Feinberg, "
        "1986; Prelec e Simester, 2001), o papel do cartão linha por linha, a conta de um ano (R$ 174,90 contra R$ 60), o que o Código de "
        "Defesa do Consumidor manda a loja informar (art. 52) e proíbe (venda casada, art. 39), e o preço à vista que a Lei 13.455/2017 "
        "permite. E quem paga o desconto de todo mundo.")
TAGS = ["cartão de loja", "loja de departamento", "como as lojas ganham dinheiro", "cartão da loja vale a pena", "venda casada",
        "seguro do cartão", "desconto no cartão", "educação financeira", "Tião Poupador"]
PERGUNTA = "Quantos cartões de loja você tem na carteira hoje? Escreve só o número. Se algum veio com proteção que você nunca pediu, escreve: tinha proteção."
GIF = "foto"
