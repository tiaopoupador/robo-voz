# Cenas do video 24 MODELADO (longo so motion: O Tiao Ganhou na Loteria e Apareceu na Portaria no Dia Seguinte).
# Roteiro: roteiros/24-ganhou-na-loteria.md. 10/12/2026: modelo Tuco Investe «Voce Ganhou na Loteria (E Apareceu no Trabalho no Dia
# Seguinte)», uy7ykb0XPhM, 631 mil views, 8,3x (ficha 24-preparo.md).
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com gente e as capas saem da Manus.
# Motion: as seis bolinhas acendendo, o bolo dividido em vinte fatias, a mordida de 30% do imposto, o calendario de noventa dias, o
# extrato do emprestimo do Gilmar (JUROS R$ 480 em vermelho) e o PLACAR DOS VINTE (quadro de cortica com alfinetes verde, amarelo e
# vermelho).
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import VAZIO
from fabrica.videos.v08.cenas import IMG as _I8
from fabrica.videos.v13.cenas import GILMAR, ROSE
from fabrica.videos.v14.cenas import FABIANO
from fabrica.videos.v19.cenas import RENATO
from fabrica.videos.v21.cenas import IMG as _I21, NAIR
from fabrica.videos.v22.cenas import IMG as _I22

IMG = {"portaria": _I8["portaria"], "portaria-balcao": _I22["portaria-balcao"], "cozinha-interior": _I21["cozinha-interior"],
       "quintal-interior": _I21["quintal-interior"]}
IMG["copa-funcionarios"] = ("cf", "", "The staff break room in the basement of an elegant building: a formica table, metal lockers, a "
                            "cork board on the wall with a blank paper pinned, a thermos of coffee, a fluorescent light." + VAZIO)
IMG["agencia-sala"] = ("cf", "", "A small private meeting room inside a bank branch: a desk with three chairs, glasses of water, a closed "
                       "door, a plant, a BLANK wall (no logos, no letters)." + VAZIO)
IMG["escada-servico"] = ("cf", "", "The service staircase of an elegant building: grey concrete steps, a metal handrail, a small window "
                         "with morning light." + VAZIO)
_T = "tiao-ficha-oficial.jpg"
LURDES = "Dona Lurdes, the building cleaner: Brazilian woman about 60, dark skin, short grey hair, a light-blue cleaning uniform"
GARAGISTA = "a young parking attendant about 24, brown skin, a cap, a grey uniform polo"
GOLPISTA = ("a man about 45, light skin, slicked-back hair, an impeccable navy-blue suit, a golden pin on the lapel, a brown leather "
            "folder, a wide smile")
IMG.update({
 "meta-degrau-papel":   ("meta", _T, "cf:portaria"),
 "meta-cracha":         ("meta", _T, "cf:portaria-balcao"),
 "meta-assina-verso":   ("meta", _T, "cf:portaria-balcao"),
 "meta-copa-gilmar":    ("meta", _T, "cf:copa-funcionarios"),
 "meta-rose-canto":     ("meta", _T, "cf:copa-funcionarios"),
 "meta-renato-folheto": ("meta", _T, "cf:portaria-balcao"),
 "meta-gilmar-extrato": ("meta", _T, "cf:copa-funcionarios"),
 "meta-agencia":        ("meta", _T, "cf:agencia-sala"),
 "meta-gilmar-alivio":  ("meta", "nenhuma", "cf:portaria"),
 "meta-telhado-mae":    ("meta", "nenhuma", "cf:quintal-interior"),
 "meta-celular-escada": ("meta", _T, "cf:escada-servico"),
 "meta-rose-volta":     ("meta", _T, "cf:portaria"),
 "meta-homem-pasta":    ("meta", _T, "cf:portaria-balcao"),
})
PEDIDO = {
 "meta-degrau-papel": f"6:30 a.m., the stone steps at the entrance of an elegant building. {GILMAR}, sits on the step, pale, holding a "
                      "small paper with both hands; Tiao (the man from the reference, a backpack) crouches beside him showing his phone, "
                      "serious. The screen is NOT visible. No readable text.",
 "meta-cracha": f"The marble lobby of an elegant building. Tiao (the man from the reference, doorman uniform) calmly swipes his badge on "
                f"a time clock; behind him {GILMAR}, mouth open, arms raised in disbelief. No readable text.",
 "meta-assina-verso": f"The porter's desk of an elegant building. Tiao (the man from the reference) and {GILMAR}, side by side, sign the "
                      "back of two small paper receipts with a desk pen; Gilmar's hand shakes. No readable text.",
 "meta-copa-gilmar": f"A staff break room in a basement. {GILMAR}, stands on a chair, excited, holding up his phone; around him, building "
                     f"staff in uniforms clap, among them {LURDES}, and {GARAGISTA}. Tiao (the man from the reference) watches by the "
                     "cork board, quiet. The screen is NOT visible. No readable text.",
 "meta-rose-canto": f"A staff break room in a basement. {ROSE}, sits in a corner crying quietly, pressing a small paper receipt to her "
                    "chest; Tiao (the man from the reference) crouches in front of her, gentle. No readable text.",
 "meta-renato-folheto": f"The porter's desk of an elegant building, afternoon. {RENATO}, in slippers, leans on the desk with a big smile, "
                        "sliding a glossy car brochure toward Tiao (the man from the reference), who stays serious. No readable text.",
 "meta-gilmar-extrato": f"Night in a staff break room. {GILMAR}, sits showing his phone to Tiao (the man from the reference), who reads "
                        "it with a frown; a thermos of coffee on the table. The screen is NOT visible. No readable text.",
 "meta-agencia": f"A small private room in a bank branch. Tiao (the man from the reference), {GILMAR}, and {ROSE}, sit side by side in "
                 "their best Sunday clothes, holding documents, a bank employee in front of them pouring water. No readable text, no logos.",
 "meta-gilmar-alivio": f"Morning on a city sidewalk in front of a bank. {GILMAR}, stops with closed eyes, breathing deep, relieved, a "
                       "stamped paper in his hand. No readable text.",
 "meta-telhado-mae": f"Sunny day, a simple countryside house. Two workers replace broken roof tiles; {NAIR}, watches from the yard with a "
                     "hand on her mouth, moved. No readable text.",
 "meta-celular-escada": "The service staircase of an elegant building. Tiao (the man from the reference, doorman uniform) looks at his "
                        "phone fallen on a step, the screen cracked, his hand on his head. No readable text.",
 "meta-rose-volta": f"6:31 a.m., the entrance of an elegant building. {ROSE}, in her cleaning uniform with a lunch bag, walks in right "
                    "behind Tiao (the man from the reference, doorman uniform), both with a small calm smile. No readable text.",
 "meta-homem-pasta": f"10 a.m., the porter's desk of an elegant building. {GOLPISTA}, opens a contract on the desk; {GILMAR}, holds a pen, "
                     "hopeful; Tiao (the man from the reference) pulls the first page toward him, serious. No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "O Tião Ganhou na Loteria e Apareceu na Portaria no Dia Seguinte"
MODELO = {"id": "uy7ykb0XPhM", "canal": "@tucoinveste", "vezes": 8.3}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "MILIONÁRIO E NA PORTARIA?"
# 3 capas (Ed, 10/12)
CAPA_LETRAS = {"A": ("MILIONÁRIO E NA PORTARIA?", "MILIONÁRIO", "amarelo"), "B": ("1 MILHÃO NO BOLSO", "1 MILHÃO", "amarelo"),
               "C": ("POR QUE ELE VOLTOU?", "VOLTOU?", "vermelho")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "O bolão acertou|a *MEGA DA VIRADA*.|E ele foi|*TRABALHAR* às 6h31."
REELS_EMOJI = "1f631"
PUBLICA = "2027-01-06 18:00"
PUBLICA_TXT = "quarta, 06/01, às 18h (Brasília, 21h em Lisboa)"
PRAZO = "segunda, 04/01 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2027-01-04T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (a ESQUERDA, o protagonista de uniforme, calmo, mao no queixo, meio sorriso, um
# bilhete brilhando no bolso; a DIREITA, um homem inclinado sobre o balcao, apontando um papel; fundo do lugar de trabalho).
CAPA = (_T, f"Flat 2D cartoon, the bright marble lobby of an elegant building. LEFT: Tiao (the man from the reference, doorman uniform) "
            "leans on the porter's desk, calm, chin on his hand, a half smile, a small lottery receipt GLOWING in his shirt pocket. RIGHT: "
            f"{RENATO}, leans over the desk with a greedy smile, pointing at a glossy car brochure. Leave the TOP area empty for the "
            "title text.", "bilhete-no-bolso")
CAPAS_TESTE = [
    (_T, f"Alert mood, dawn at the stone steps of an elegant building: {GILMAR}, sitting pale holding a small paper with both hands, and "
         "Tiao (the man from the reference) showing his phone, six glowing lottery balls floating above them. Leave the top third empty "
         "for the title text.", "seis-bolinhas"),
    (_T, "DRAMA mood, a staff break room: a cork board with twenty blank name cards and colored pins (green, yellow, red); Tiao (the man "
         "from the reference, doorman uniform) pins a green one, serious. Leave the top third empty for the title text.", "placar-dos-vinte"),
]
DESC = ("Seis e meia da manhã, na calçada do prédio: o Gilmar, porteiro da noite, segura o papel do bolão dos vinte funcionários. Seis "
        "números. A cota de cada um, depois do imposto: um milhão e doze mil reais. E o Tião passa o crachá às 6h31, como todo dia.\n\n"
        "Neste vídeo: o imposto de 30% na fonte (Lei 4.506/1964, art. 14), os 90 dias para buscar o prêmio e o destino do que não é "
        "buscado (Lei 13.756/2018), o nome e o CPF no verso do recibo da cota, a dívida a 6% ao mês que dobra em um ano, e o que "
        "aconteceu com ganhadores de loteria na Suécia (Cesarini e outros, 2017; Lindqvist e outros, 2020). E o placar dos vinte: quem "
        "deixou o dinheiro quieto e quem perdeu quarenta mil em uma semana. A história é ficção; as regras são as da Caixa.")
TAGS = ["ganhou na loteria", "mega da virada", "bolão", "ganhador da mega sena", "o que fazer se ganhar na loteria",
        "imposto prêmio loteria", "educação financeira", "porteiro", "Tião Poupador"]
PERGUNTA = "Se você acertasse a sua cota de um milhão, voltaria ao trabalho no dia seguinte? Escreve só sim ou não."
GIF = "foto"
