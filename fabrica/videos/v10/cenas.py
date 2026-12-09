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
 "meta-caixa-18":      ("meta", _T, "cf:fundo-banquinho"),
 "meta-fila-18":       ("meta", _T, "cf:fundo-banquinho"),
 "meta-balcao-caixa":  ("meta", _T, "cf:fundo-banquinho"),
 "meta-envelope":      ("meta", "nenhuma", "cf:fundo-banquinho"),
 "meta-onibus":        ("meta", _T, "cf:fundo-banquinho"),
 "meta-porta-giratoria": ("meta", _T, "cf:fundo-banquinho"),
 "meta-sala-gerente":  ("meta", _T, "cf:fundo-banquinho"),
 "meta-monitor":       ("meta", _T, "cf:fundo-banquinho"),
 "meta-valeria-pasta": ("meta", _V, "cf:fundo-banquinho"),
 "meta-cobertura":     ("meta", _T, "cf:fundo-banquinho"),
 "meta-suv-laco":      ("meta", _MS, "cf:fundo-banquinho"),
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

# ---------------- parte 2: a montagem, fala a fala (09/12, depois da voz) ----------------
CAP_NOMES = {"Abertura (é um Reels: entende-se sozinha)": "O gerente na porta", "No episódio anterior": "No episódio anterior",
             "O vermelho": "Degrau 1: o vermelho", "Duzentos reais": "Degrau 2: R$ 200", "Dois mil reais": "Degrau 3: R$ 2 mil",
             "Quinze mil": "Degrau 4: R$ 15 mil", "Quarenta e quatro mil": "Degrau 5: R$ 44 mil", "Os andares de cima": "Os andares de cima",
             "A mesma pessoa": "A mesma pessoa", "O próximo": "A SUV do Marcos"}
FORTES = {"banco", "gerente", "saldo", "vermelho", "degrau", "juros", "cheque", "especial", "limite", "pix", "cartão", "rotativo",
          "cadastro", "tarifa", "lei", "resolução", "valéria", "marcos", "fabrício", "porcelana", "fila"}
CLIMA = {0: "alerta", 1: "drama", 4: "drama", 6: "calma", 8: "tensao", 10: "curiosa", 11: "drama", 12: "virada", 13: "calma",
         14: "reflexiva", 16: "curiosa", 18: "calma", 20: "tensao", 21: "calma", 22: "curiosa", 24: "reflexiva", 26: "tensao",
         28: "curiosa", 31: "drama", 32: "virada", 33: "drama", 35: "curiosa", 37: "calma", 40: "reflexiva", 43: "calma", 44: "gancho"}
# som de cinema (premium.md 7): o coracao no sinal de menos e na frase da sala; o burburinho da agencia na fila
AMB = [("coracao", 9, "menos trezentos", 8, 0.35), ("coracao", 31, "não pode perder", 8, 0.4), ("coracao", 44, "uma pergunta", 6, 0.3)]

def tiao(pose, lado=1): return (RUA, pose, lado)
ESCADA = ["− R$ 300", "R$ 200", "R$ 2 mil", "R$ 15 mil", "R$ 44 mil", "a cobertura"]
def degrau(i): return li(ESCADA, i, "A escada do saldo")

L = {
 # 0. Abertura (Reels)
 0: [("^", "I", "meta-sala-gerente"), ("com café", "M", fr("«*Seu Tião*»", "com café na porcelana")),
     ("Doze anos antes", "I", "meta-fila-18"), ("Não tem o que fazer", "I", "meta-balcao-caixa")],
 1: [("^", "C", tiao("P1", 1)), ("O banco não mudou", "M", fr("O banco não mudou de cara.", "Mudou o *número* do lado do meu nome."))],
 2: [("^", "M", degrau(0)), ("o que ele te cobra", "M", ic([("💸", "o que ele te cobra", False, "te cobra"), ("🎁", "o que ele te oferece", False, "te oferece"),
                                                           ("🗣️", "como o gerente fala contigo", False, "falar contigo")], "Em cada saldo")),
     ("dezoito anos", "C", tiao("P2", -1)), ("de graça", "M", fr("O que o banco é *obrigado por lei*", "a te dar de graça"))],
 3: [("^", "C", tiao("P3", 1)), ("uma frase", "M", fr("Uma frase que eu *nunca mais* esqueci.")), ("puxa a cadeira", "C", tiao("P2", -1))],
 # 1. No episodio anterior
 4: [("^", "M", cel("Banco", [("Saldo", "R$ 44.000,00", True)], [0])), ("No portão", "M", ba([("O que o Marcos viu", 44000, VERDE), ("No portão", 100000, AMAR),
                                                                                         ("No mercadinho", 500000, VERM)], "O boato")),
     ("desmenti", "C", tiao("P4", 1))],
 5: [("^", "M", fr("Boato. Pedido de empréstimo.", "Ligação de *golpe*.")), ("A Valéria", "C", tiao("P1", -1)), ("Para os dois", "M", fr("«*Para os dois.*»", "o bilhete da Valéria")),
     ("o telefone da portaria", "I", "meta-cobertura@b"), ("sabia o meu nome", "M", fr("Doze anos de conta.", "A primeira vez que o banco *sabia o meu nome*."))],
 6: [("^", "C", tiao("P2", 1))],
 7: [("^", "I", "meta-cobertura"), ("o saldo muda a cara", "C", tiao("P3", -1))],
 # 2. O vermelho
 8: [("^", "M", degrau(0)), ("primeiro emprego", "C", tiao("P2", 1)), ("quinhentos reais", "M", nu(500, "Limite do cheque especial", "que eu nunca pedi", cor=VERM, emoji="🏦")),
     ("caixa eletrônico", "I", "meta-caixa-18"),
     ("quinhentos e doze", "M", conta("No caixa eletrônico", [("Meus", 12), ("Do banco (limite)", 500)], total="«Saldo disponível»", neutro=True))],
 9: [("^", "M", ic([("👟", "um tênis", False, "tênis"), ("🍕", "uma pizza para a turma", False, "pizza"), ("📱", "crédito no celular", False, "crédito")], "Trezentos e doze reais")),
     ("Gastei", "M", conta("De quem era o dinheiro", [("Meus", -12), ("Do banco", -300)], total="Saldo")),
     ("juros do cheque especial", "M", fr("juros do *cheque especial*", "a linha pequena do extrato")), ("criou perna", "C", tiao("P4", 1))],
 10: [("^", "C", tiao("P2", -1)), ("Resolução", "M", ci("Conselho Monetário Nacional", "2019", "Resolução 4.765 (site do Banco Central)",
                                                          "Juros do cheque especial: no máximo 8% ao mês.")),
      ("nem esse teto", "M", fr("Quando eu tinha 18,", "*nem teto* tinha.")),
      ("trezentos reais esquecidos", "M", ba([("Hoje", 300, AMAR), ("Em 1 ano, a 8% ao mês", 755, VERM)], "R$ 300 esquecidos no vermelho")),
      ("Mais que o dobro", "M", fr("*Mais que o dobro*,", "por um tênis e uma pizza."))],
 11: [("^", "I", "meta-fila-18"),
      ("A moça do caixa", "I", "meta-balcao-caixa"), ("Não tem o que fazer", "M", fr("«Não tem o que *fazer*.»"))],
 12: [("^", "C", tiao("P1", 1)), ("linha miúda", "M", ci("Conselho Monetário Nacional", "2019", "Resolução 4.765, artigo 4º",
                                                          "Se você pedir um limite menor, o banco não pode impor mais de R$ 500.")),
      ("No vermelho", "M", fr("No vermelho, o banco não te vê como cliente.", "Te vê como *juros*."))],
 13: [("^", "C", tiao("P3", -1)), ("deixa o seu like", "M", fr("Já leu «saldo disponível» e achou que era seu?", "Deixa o seu *like*.")),
      ("sinal de menos", "C", tiao("P1", 1))],
 # 3. Duzentos reais
 14: [("^", "M", degrau(1)), ("Seu Lourival", "M", fr("«Quanto tempo vocês aguentam *sem salário*?»", "o Seu Lourival, no churrasco")),
      ("nem uma semana", "C", tiao("P4", -1)), ("cinco meses", "M", nu(5, "Meses para sair do vermelho", "cortando o lanche da firma", fmt="num", cor=VERDE, emoji="🥪")),
      ("duzentos reais positivos", "M", nu(200, "Saldo positivo", "pela primeira vez", cor=VERDE, emoji="🙂")),
      ("tirou a tarifa", "M", cel("Extrato", [("Tarifa do pacote de serviços", -12.90, False)], [0]))],
 15: [("^", "I", "meta-balcao-caixa@b"), ("o sorriso desligava", "C", tiao("P1", 1)),
      ("número da senha", "M", fr("Eu não era cliente.", "Eu era o *número da senha*."))],
 16: [("^", "C", tiao("P4", -1)), ("Resolução três mil", "M", ci("Conselho Monetário Nacional", "2010", "Resolução 3.919, artigo 2º",
                                                                  "Serviços essenciais: o banco não pode cobrar de pessoa física.")),
      ("O cartão de débito", "M", ic([("💳", "cartão de débito", False, "cartão de débito"), ("🏧", "até 4 saques por mês", False, "quatro saques"),
                                      ("🔁", "até 2 transferências na mesma instituição", False, "duas transferências"),
                                      ("🧾", "até 2 extratos por mês", False, "dois extratos"), ("🌐", "consultas pela internet", False, "consultas")], "De graça, por lei")),
      ("serviços essenciais", "M", fr("Chama *serviços essenciais*."))],
 17: [("^", "M", ci("Banco Central", "2020", "Resolução BCB 19, artigo 3º", "Pix de graça para pessoa física: mandar, comprar e receber.")),
      ("anos depois", "M", conta("A cesta que eu não usava", [("Por mês", -12.90), ("Por ano", -154.80), ("Em 6 anos", -928.80)], total="Pago à toa", neutro=True)),
      ("Com duzentos reais", "C", tiao("P3", 1)), ("a lei dá", "M", fr("O banco não te dá nada.", "Mas a *lei dá*, e é você que tem de pedir."))],
 # 4. Dois mil reais
 18: [("^", "M", degrau(2)), ("caía certinho", "C", tiao("P2", -1)), ("letra dourada", "I", "meta-envelope"),
      ("que eu nunca pedi", "M", nu(2000, "Limite do cartão", "pré-aprovado, sem eu pedir", cor=AMAR, emoji="✉️"))],
 19: [("^", "I", "meta-envelope@b"), ("Eu não mudei", "C", tiao("P1", 1)),
      ("dá para vender", "M", fr("Você deixou de ser invisível.", "Virou alguém para quem *dá para vender*."))],
 20: [("^", "C", tiao("P4", -1)), ("rotativo", "M", fr("Paga o mínimo da fatura:", "o resto vira *juros*.")),
      ("lei do Desenrola", "M", ci("Lei 14.690", "2023", "Desenrola, artigo 28 (Planalto)", "Juros e encargos do rotativo não passam do valor original da dívida.")),
      ("no máximo", "M", ba([("A dívida", 1000, AMAR), ("No máximo, com juros e encargos", 2000, VERM)], "O teto do rotativo"))],
 21: [("^", "C", tiao("P2", 1)), ("Fatura paga inteira", "M", fr("Fatura paga *inteira*,", "todo mês.")),
      ("se inscreve", "M", fr("Quer ver o banco *te calcular*?", "Se inscreve no canal."))],
 # 5. Quinze mil
 22: [("^", "M", degrau(3)), ("de dois mil para seis mil", "M", ba([("Antes", 2000, AMAR), ("Sem eu pedir", 6000, VERM)], "Limite do cartão")),
      ("cliente especial", "I", "meta-onibus"),
      ("título de capitalização", "M", cel("Ofertas para você", [("Título de capitalização", "Contratar", False), ("Seguro de vida", "Contratar", False),
                                                               ("Consórcio de carro", "Contratar", False)], [0, 1, 2]))],
 23: [("^", "C", tiao("P3", -1)), ("Lei Complementar", "M", ci("Lei Complementar 166", "2019", "cadastro positivo (Planalto)",
                                                                "O nome entra sozinho; avisam em 30 dias; sair é de graça.")),
      ("Conta de luz", "M", fr("Conta paga na data", "vira *ponto a seu favor*."))],
 24: [("^", "I", "meta-onibus@b"), ("ninguém do banco me ligou", "C", tiao("P1", 1)),
      ("mensagens automáticas", "M", cel("Aplicativo do banco", [("Olá, cliente especial!", "", True), ("Oferta nova para você", "Contratar", False)], [0])),
      ("Ele te calcula", "M", fr("Com quinze mil, o banco não te conhece.", "*Ele te calcula.*"))],
 25: [("^", "C", tiao("P2", -1)), ("o banco não mudou", "M", fr("O banco não mudou de cara.", "Mudou o *número* do lado do meu nome."))],
 # 6. Quarenta e quatro mil
 26: [("^", "M", degrau(4)), ("pasta azul", "I", "meta-valeria-pasta@b"), ("Terça-feira", "I", "meta-porta-giratoria"),
      ("Seu Tião", "I", "meta-sala-gerente"), ("Fabrício", "M", fr("«Fabrício, o seu gerente.", "Fui eu que liguei para a portaria.»"))],
 27: [("^", "I", "meta-sala-gerente@b"), ("louça lascada", "C", tiao("P1", -1))],
 28: [("^", "I", "meta-monitor"), ("Doze anos sem um atraso", "M", fr("«Doze anos sem um atraso, Seu Tião.", "O sistema *separou o seu nome*.»")),
      ("Foi o número", "M", fr("Não foi o bairro que contou.", "Foi o *número* que me apresentou."))],
 29: [("^", "I", "meta-monitor@b"), ("três papéis", "M", ic([("🧓", "previdência", False, "previdência"), ("🎟️", "título de capitalização", False, "título"),
                                                              ("💼", "investimento «exclusivo»", False, "exclusivo")], "O que ele queria vender")),
      ("letra pequena", "M", fr("Em voz alta: o *rendimento*.", "Em letra pequena: a *taxa*."))],
 30: [("^", "M", ic([("💰", "Quanto custa por ano, em reais?", False, "Quanto custa"),
                                                         ("🔓", "Se eu precisar amanhã, pago multa?", False, "amanhã"),
                                                         ("🤝", "Quanto o senhor ganha se eu assinar?", False, "quanto ganha")], "As 3 perguntas")),
      ("não respondeu", "C", tiao("P4", -1))],
 31: [("^", "I", "meta-sala-gerente"), ("não pode perder", "M", fr("«Seu Tião, o senhor agora é o tipo de cliente", "que a gente *não pode perder*.»")),
      ("dezoito anos", "I", "meta-fila-18@b"), ("Era um preço", "M", fr("A frase não era um elogio.", "*Era um preço.*"))],
 32: [("^", "C", tiao("P2", 1)), ("ganhava com a minha assinatura", "M", fr("Quem me oferecia ganhava com a minha assinatura,", "e *não me disse quanto*.")),
      ("Caneca velha", "M", fr("*Caneca velha, bolso cheio!*"))],
 33: [("^", "I", "meta-porta-giratoria@b"), ("Era a Valéria", "I", "meta-valeria-pasta"),
      ("financiamento da SUV", "M", fr("A SUV foi vendida.", "A dívida *ficou*.")), ("escondeu a pasta", "I", "meta-valeria-pasta@b")],
 34: [("^", "C", tiao("P1", -1)), ("continua devida", "M", fr("A desculpa em voz alta", "continua *devida*."))],
 # 7. Os andares de cima
 35: [("^", "M", degrau(5)), ("Mas eu sei da portaria", "I", "meta-cobertura"),
      ("Ele é o banco do morador", "M", fr("Ele não vem do banco do morador.", "*Ele é* o banco do morador."))],
 36: [("^", "C", tiao("P2", 1)), ("sobe de elevador", "I", "meta-cobertura@b"), ("sou eu", "C", tiao("P3", -1))],
 37: [("^", "C", tiao("P4", 1)), ("nenhum banco te mostra", "M", fr("Em que saldo começa cada tratamento,", "*nenhum banco te mostra*.")),
      ("o que é de graça", "M", fr("O que é de graça por lei", "é de graça em *qualquer degrau*."))],
 38: [("^", "C", tiao("P1", -1))],
 39: [("^", "C", tiao("P2", 1)), ("FinMoovi", "V", "banco:FM:9-apanhado-geral/apanhado__app-tour__horizontal.mp4"), ("adiar o aviso", "C", tiao("P3", -1))],
 # 8. A mesma pessoa
 40: [("^", "I", "meta-onibus"), ("rapaz de dezoito anos", "I", "meta-fila-18@b")],
 41: [("^", "I", "meta-caixa-18@b"), ("senhor de terno", "I", "meta-cobertura"),
      ("montado para funcionar", "M", fr("Não é defeito do banco.", "É o jeito que ele foi *montado* para funcionar."))],
 42: [("^", "M", fr("O saldo muda.", "*Você não.*")), ("pede o que é seu", "M", ic([("⚖️", "pede o que é seu por lei", False, "pede o que é seu"),
                                                                                   ("💰", "pergunta quanto custa em reais", False, "quanto custa"),
                                                                                   ("🤝", "pergunta quanto ganha quem te vende", False, "quanto ganha")], "Em qualquer degrau"))],
 43: [("^", "C", tiao("P3", 1)), ("comentários", "C", tiao("P1", -1))],
 # 9. O proximo
 44: [("^", "I", "meta-suv-laco"), ("Ganhei no sorteio", "I", "meta-suv-laco@b"), ("na segunda", "M", fr("Segunda, sete da manhã.", "O Marcos na portaria, com *uma pergunta*."))],
 45: [("^", "M", fr("O Marcos ganhou uma SUV *na festa da firma*.", "E o porteiro tinha R$ 44 mil guardados.")), ("Clica agora", "C", tiao("P2", -1))],
}
