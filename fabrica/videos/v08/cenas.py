# Cenas do video 08 MODELADO (Tiao Conversa: A Regra dos R$ 1.000 do Tiao). Roteiro: roteiros/08-regra-dos-mil.md. Fatos: fabrica/biblia.md.
# 30/11/2026: modelo Investidor Sincero «A Regra dos R$1.000», 67x (ficha 08-preparo.md).
# Regras desta montagem (premium.md): balao SO com a fala dita; cada lei, livro e numero com o seu cartao; a lista viva (cada
# item acende na palavra e o mouse da o check); a linha do tempo das contas que caem e a peca nova do video; coracao no susto.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, rua_dia, rua_noite, ponto, portao, foco, cel, conta, CANECA_D)
from fabrica.videos.v03.cenas import IMG as _I3

RUA = "fundo-banquinho"
IMG = {k: _I3[k] for k in ("fundo-banquinho", "selo-tiao-cafe")}
# o fundo novo: a entrada do predio onde o Tiao e porteiro (Cloudflare gratis, sem gente). A turma entra por cima, de perto.
IMG["portaria"] = ("cf", "", "Street-level view of the entrance of an elegant modern apartment building in a Brazilian city center on a sunny day: "
                   "three wide light-stone steps leading to a big glass door with a golden frame, two potted palm plants, a clean sidewalk in the "
                   "lower third of the image, soft shadows. Empty: NOBODY, no people, no figures, no cars, no readable text, no signs.")
_T = "tiao-ficha-oficial.jpg"
_M = "marcos-neutro.jpg + marcos-referencia.jpg + tiao-ficha-oficial.jpg"
TITULO = "A Regra dos R$ 1.000 do Tião: o Número Que Te Tira da Corrida dos Ratos"
MODELO = {"id": "RCb11-U7byA", "canal": "@CanalInvestidorSincero", "vezes": 67.0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "O NÚMERO É MIL"
CAPA_LETRAS = {"A": ("SAIA DA CORRIDA", "CORRIDA", "amarelo"), "B": ("O NÚMERO É MIL", "MIL", "amarelo"),
               "C": ("GANHOU AUMENTO E SUMIU", "SUMIU", "vermelho"), "D": ("R$ 1.000 MUDAM TUDO", "R$ 1.000", "verde")}
VINHETA = 4  # a vinheta entra depois da fala 4 («Vamos começar?»)
REELS_DE = 1
REELS_TOPO = "Ganhou *R$ 1.400* de aumento...|e um ano depois pediu|*R$ 100* emprestado|ao porteiro!"  # 01/12: frase isca do Short do gancho
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-03 09:00"
PUBLICA_TXT = "quinta, 03/12, às 9h (Brasília, 12h em Lisboa)"
PRAZO = "segunda, 30/11, até as 22h de Brasília (o vídeo vai ao ar terça às 10h)"
PRAZO_ISO = "2026-11-30T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o homem tranquilo na varanda com o cafe, a esquerda; a rua cheia e apressada,
# a direita; duas linhas de titulo no alto, a direita).
CAPA = (_T, "Flat 2D cartoon, warm morning light. LEFT, big and close: Tiao relaxed on a simple porch armchair, legs crossed, calm half smile, "
            "holding a plain white enamel mug with a chipped rim. RIGHT, seen from his porch: a busy city avenue far below and away, packed with "
            "cars, yellow buses and tiny hurried people on the sidewalks, a traffic jam going to the horizon. Leave the TOP RIGHT quarter empty "
            "(plain sky) for two big lines of title text.", "varanda-e-transito")
CAPAS_TESTE = [
    (_M, "TENSION mood, red and dark blue. A giant hamster wheel made of metal in the middle of a street; inside it, Marcos (tall slim man, gelled dark "
         "hair, white shirt, big silver watch) runs sweating, holding a car key; OUTSIDE the wheel, on the right, Tiao (short chubby man, mustard polo, "
         "thin mustache) stands calm with his white chipped mug, watching. Leave the top third empty for the title text.", "rodinha"),
    (_T, "MONEY mood, yellow and green. Tiao big on the LEFT, pointing with his short yellow carpenter pencil at a huge golden banknote shape floating on "
         "the RIGHT (a blank golden rectangle, NO numbers, NO letters), with a small green arrow going up behind it. Simple cream background. "
         "Leave the top third empty for the title text.", "nota-dourada"),
    (_M, "BEFORE AND AFTER mood, split image. LEFT half, grey and stressed: Marcos next to a shiny black pickup truck, pulling his hair, bills flying "
         "around him. RIGHT half, warm and green: Tiao smiling on a simple doorstep, holding his phone with a rising green chart (no text). "
         "A thick white line between the halves. Leave the top third empty for the title text.", "antes-depois"),
]
DESC = ("O Marcos ganhou R$ 1.400 de aumento. Um ano depois, no dia 20, estava pedindo R$ 100 emprestado na fila do açougue. Isso tem nome: "
        "corrida dos ratos.\n\n"
        "Neste vídeo o Tião mostra os três motores que fazem o seu aumento sumir, como calcular o seu número de saída (o custo do mês vezes 200, "
        "com o piso da poupança que está na Lei 12.703 de 2012) e a regra dos mil reais: os primeiros R$ 1.000 de todo mês já têm dono, e metade "
        "de todo aumento futuro também. Para quem ganha pouco, a regra começa por juntar os primeiros mil. E o caminho até a saída é uma lista de "
        "contas que o seu dinheiro passa a pagar, uma de cada vez: o celular, as contas da casa, o aluguel, o mercado, a vida inteira. "
        "A conta usa o piso de 0,5% ao mês e não é promessa de rendimento.")
TAGS = ["regra dos 1000 reais", "corrida dos ratos", "como sair da corrida dos ratos", "número de saída", "quanto preciso para viver de renda",
        "como guardar dinheiro ganhando pouco", "juntar os primeiros mil reais", "juros compostos", "pai rico pai pobre", "poupança",
        "pague-se primeiro", "educação financeira", "Tião Poupador", "Tião Conversa"]
PERGUNTA = "Qual é o seu número de saída (o custo do seu mês vezes 200) e qual conta você quer que o seu dinheiro pague primeiro?"
CAP_NOMES = {"No episódio anterior": "No episódio anterior", "Abertura (é um Reels: entende-se sozinha)": "O aumento que sumiu",
             "Qual é o número": "Qual é o número?", "Os três motores": "Os três motores", "A linha de chegada": "O número de saída",
             "A regra dos mil": "A regra dos mil reais", "Uma conta de cada vez": "Uma conta de cada vez",
             "O que o Marcos fez": "O que o Marcos fez", "O próximo": "O bairro soube"}
FORTES = {"mil", "número", "saída", "regra", "marcos", "sandra", "valéria", "aumento", "picape", "aluguel", "celular", "mercado", "motor",
          "corrida", "piso", "lei", "livro"}
GIF = "foto"
REELS_TOPO = "Ganhou *R$ 1.400* de aumento|e um ano depois|pediu *R$ 100*|emprestado!"
REELS_EMOJI = "1f631"
PLAYLIST = "tiao-conversa"

CLIMA = {0: "drama", 1: "alerta", 5: "calma", 7: "curiosa", 8: "tensao", 10: "calma", 13: "humor", 16: "curiosa", 19: "reflexiva", 21: "curiosa",
         25: "calma", 28: "tensao", 30: "drama", 31: "virada", 35: "reflexiva", 39: "curiosa", 43: "tensao", 44: "virada", 47: "drama",
         48: "calma", 50: "virada", 52: "drama", 53: "humor", 55: "reflexiva", 56: "gancho"}
# som de cinema (premium.md 7): passaros de manha na portaria, o coracao no numero do Marcos e no saldo que ele viu, grilos no portao
AMB = [("passaros", 7, "^", 14, 0.2), ("coracao", 28, "um milhão", 9, 0.4), ("coracao", 47, "quase trinta e sete", 8, 0.35),
       ("passaros", 52, "^", 12, 0.2), ("grilos", 54, "De noite", 9, 0.22), ("coracao", 56, "O Marcos viu", 8, 0.4)]

# ---------- as pecas que se repetem ----------
def tiao(pose, lado=1): return (RUA, pose, lado)
ESQ_B = dict(x=110, y=40, larg=1080, rabo=(640, 470))  # balao de quem esta a esquerda
def PT(gente=(), baloes=(), **kw): return {"k": "turma", "fundo": "portaria", "gente": list(gente), "baloes": list(baloes), "zoom": [1.0, 1.06], **kw}
def deg(pid, pose, texto=None, g1=None, g2=None):
    """um da turma de perto, na entrada do predio (o degrau da portaria), com balao so quando a fala dele e dita"""
    return PT([GE(pid, (pose, None), x=700)], [B(texto, 0, g1, g2, **ESQ_B)] if texto else [])
def rua(pid, pose, texto=None, g1=None, g2=None):
    """30/11 (biblia): o fundo rua_dia e a CASA DA VALERIA. Os outros ficam na esquina da rua, no ponto de onibus (neutro)."""
    if pid == "valeria": return rua_dia([GE(pid, (pose, None), x=700)], [B(texto, 0, g1, g2, **ESQ_B)] if texto else [], carro=False)
    return ponto([GE(pid, (pose, None), x=700)], [B(texto, 0, g1, g2, **ESQ_B)] if texto else [], perto=True)
CONTAS = ["o celular", "luz, água, gás e internet", "o aluguel", "o mercado", "a vida inteira"]
def caiu(i): return li(CONTAS, i, "Com R$ 1.000 por mês, o seu dinheiro paga:")
MSG = cel("Mensagem nova", [("Olá, Dona Cida!", "", True), ("O seu remédio de pressão acaba no dia 20.", "", False)], [1])

L = {
 # 0. No episodio anterior
 0: [("^", "M", rua("cida", "P04")), ("mensagem", "M", MSG), ("de graça", "M", fr("O remédio de pressão: *de graça*", "pelo Farmácia Popular")),
     ("dia cinco", "M", deg("marcos", "P05")), ("cem reais", "M", nu(100, "A dívida do açougue", "paga no dia 5", cor=VERDE, emoji="🥩")),
     ("Perguntou", "M", deg("marcos", "P06", "Tião, e se eu quiser guardar de verdade? Qual é o número?", "Tião", "número")),
     ("buzinou", "M", fr("E a Sandra *buzinou*."))],
 # 1. Abertura (Reels)
 1: [("^", "M", ba([("Antes", 7000, AMAR), ("Depois do aumento", 8400, VERDE)], "O salário do Marcos")),
     ("no dia vinte", "M", rua("marcos", "P01")), ("fila do açougue", "M", cel("Maquininha do açougue", [("Cartão do Marcos", "RECUSADO", False)], [0]))],
 2: [("^", "M", nu(16800, "A mais, em um ano", "R$ 1.400 × 12", cor=VERDE, emoji="💰")), ("mesmo aperto", "C", tiao("P1", -1)),
     ("corrida dos ratos", "M", fr("Isso tem nome: *corrida dos ratos*")),
     ("livro", "M", ci("Robert Kiyosaki", "1997", "livro «Pai Rico, Pai Pobre»", "Correr cada vez mais rápido para continuar no mesmo lugar.")),
     ("rodinha", "C", tiao("P3", 1))],
 3: [("^", "C", tiao("P2", 1)), ("ganhando mais", "M", fr("Ninguém sai dessa corrida *ganhando mais*.", "Sai por um número.")),
     ("três coisas", "M", ic([("⚙️", "os 3 motores que somem com o aumento", False, "Os três motores"), ("🏁", "o seu número de saída", False, "número de saída"),
                              ("💵", "a regra dos mil reais", False, "que eu passei")], "Até o fim, 3 coisas na mão"))],
 4: [("^", "C", tiao("P3", -1)), ("uma conta da sua casa", "M", fr("Uma conta da sua casa muda a sua vida *mais do que a última*.", "E não é a que você está pensando.")),
     ("Se você trabalha", "C", tiao("P2", 1)), ("puxa a cadeira", "M", dom_larga())],
 # 2. Qual e o numero
 5: [("^", "M", dom_perto([TI(("P08", None), x=960)]))],
 6: [("^", "C", tiao("P1", 1)), ("dez vezes", "M", ba([("Eu, o Tião", 2800, VERDE), ("Muito morador do prédio", 28000, AMAR)], "Salário por mês")),
     ("ganhar bem", "M", fr("*Ganhar bem* não é *estar bem*."))],
 7: [("^", "M", deg("marcos", "P05")), ("nota de cem", "M", nu(100, "A dívida do açougue", "paga", cor=VERDE, emoji="✅")),
     ("Aí veio a pergunta", "M", deg("marcos", "P06", "Tião, e se eu quiser guardar de verdade? Qual é o número?", "Tião", "número")),
     ("buzina", "C", tiao("P4", -1))],
 8: [("^", "M", rua("sandra", "P04")),
     ("gritou", "M", rua("sandra", "P05", "Marcos! Larga o porteiro! Desde quando quem anda de ônibus dá aula de dinheiro?", "Marcos", "dinheiro")),
     ("Dois moradores", "M", PT([GE("tiao", ("P19", None), x=960)])), ("ficou vermelho", "M", deg("marcos", "P07"))],
 9: [("^", "C", tiao("P4", 1)), ("sábado, às dez", "M", fr("*Sábado, 10 horas*", "a visita para assinar o condomínio com piscina")),
     ("Dois mil e oitocentos", "M", nu(2800, "O aluguel do condomínio", "fora a taxa de condomínio", cor=VERM, emoji="🏊")),
     ("contrato", "M", deg("marcos", "P06")), ("Guarda esse sábado", "C", tiao("P3", -1))],
 10: [("^", "M", deg("marcos", "P07")), ("falou baixo", "M", deg("marcos", "P07", "Desculpa por ela, Tião. Agora responde. Qual é o número?", "Desculpa", "número")),
      ("uma palavra só", "M", nu(1000, "O número", cor=VERDE, emoji="☝️"))],
 11: [("^", "M", deg("marcos", "P01", "Mil reais? Tião, eu ganho oito mil e quatrocentos! Mil eu gasto num fim de semana.", "Tião", "semana")),
      ("O meu problema", "M", deg("marcos", "P05", "O meu problema é outro: eu preciso é ganhar mais.", "O meu", "mais")),
      ("E eu perguntei", "M", fr("Você já ganhou mais. *Cadê?*"))],
 12: [("^", "M", deg("marcos", "P02"))],
 # 3. Os tres motores
 13: [("^", "M", rua("marcos", "P08")), ("De sete mil", "M", ba([("Antes", 7000, AMAR), ("Depois", 8400, VERDE)], "A promoção do Marcos")),
      ("a mais", "M", nu(1400, "A mais, todo mês", cor=VERDE, emoji="🎉")), ("plano", "M", rua("marcos", "P06"))],
 14: [("^", "M", ic([("📌", "o aumento vira conta fixa", False)], "Motor 1")),
      ("quatro mil cento e vinte", "M", conta("A picape, por mês", [("Parcela", -2890), ("Seguro", -380), ("Combustível", -600), ("Imposto e manutenção", -250)], total="Por mês")),
      ("nunca mais volta", "M", fr("Aumento que vira conta fixa *nunca mais* volta a ser aumento.")), ("três meses", "C", tiao("P1", 1))],
 15: [("^", "C", tiao("P2", -1)), ("Dois", "M", fr("Quantos aumentos você já teve?")), ("um só", "M", fr("Algum deles ainda existe *fora de um boleto*?"))],
 16: [("^", "M", ic([("💳", "o aumento já chega gasto", False)], "Motor 2")),
      ("O banco aumenta", "M", ic([("🏦", "o banco aumenta o limite", False, "O banco aumenta"), ("🛍️", "a loja oferece mais prazo", False, "A loja oferece"),
                                   ("🧾", "você parcela contando com o que nem caiu", False, "começa a parcelar")], "Depois de uma promoção")),
      ("O Marcos parcelou", "M", ic([("🛋️", "o sofá", True, "o sofá"), ("🔥", "a churrasqueira", True, "a churrasqueira"), ("📱", "o celular", True, "o celular")], "No mesmo trimestre")),
      ("já tinha dono", "M", rua("marcos", "P07")), ("criou perna", "C", tiao("P4", 1))],
 17: [("^", "M", ic([("📏", "a régua sobe", False)], "Motor 3")), ("roupa nova", "C", tiao("P2", 1)),
      ("Thorstein Veblen", "M", ci("Thorstein Veblen", "1899", "livro «A Teoria da Classe Ociosa»", "Consumo conspícuo: gastar para os outros verem.")),
      ("gastar para os outros", "M", fr("*Consumo conspícuo*: gastar para os outros verem"))],
 18: [("^", "M", rua_dia([GE("sandra", ("P03", None), x=600)], carro=True)), ("teve de vender", "M", rua("valeria", "P11")),
      ("A régua de uma", "M", fr("A régua de uma era o *carro da outra*."))],
 19: [("^", "M", ic([("📌", "conta fixa", False, "os três motores"), ("💳", "já chega gasto", False, "aceleram juntos"), ("📏", "a régua sobe", False, "E o mais cruel")], "Os três juntos")),
      ("progredindo", "M", rua("marcos", "P08")), ("direção da saída", "M", fr("O progresso é de verdade.", "Só não é na direção da *saída*."))],
 20: [("^", "C", tiao("P2", 1)), ("like", "C", tiao("P3", -1)), ("a pergunta é outra", "M", fr("Onde fica a *linha de chegada*?"))],
 # 4. A linha de chegada
 21: [("^", "M", deg("marcos", "P05", "Dez mil por mês? Quinze? Com quinze eu fico tranquilo.", "Dez", "tranquilo")),
      ("E eu falei", "C", tiao("P3", 1)), ("morador de cobertura", "M", fr("Já vi morador de cobertura *atrasar o condomínio*.")),
      ("três mil ou trinta mil", "M", ba([("Ganha 3 mil e depende do salário", 3000, VERM), ("Ganha 30 mil e depende do salário", 30000, VERM)], "Os dois na corrida"))],
 22: [("^", "C", tiao("P2", -1)), ("número de saída", "M", fr("O *número de saída*")),
      ("A conta eu faço", "M", fr("O custo do seu mês *× 200*", "a conta do lápis amarelo"))],
 23: [("^", "C", tiao("P3", 1)), ("Lei doze mil", "M", fr("Lei *12.703*, de 2012", "site oficial do Planalto, art. 12")),
      ("meio por cento", "M", nu(0.5, "A poupança rende, no mínimo", "com a Selic acima de 8,5% ao ano", cor=VERDE, casas=1, fmt="num", suf="% ao mês", emoji="🐷"))],
 24: [("^", "M", nu(13.75, "A Selic, a taxa básica de juros", "Banco Central, reunião de 4 de novembro de 2026", casas=2, fmt="num", suf="% ao ano", emoji="🏦")),
      ("é o piso", "M", fr("0,5% ao mês é o *piso*.", "Tem aplicação que paga mais.")), ("com folga", "C", tiao("P2", 1)),
      ("duzentas vezes", "M", fr("*200* × o custo do mês × 0,5% = *um mês de vida*"))],
 25: [("^", "M", ic([("🏠", "aluguel ou prestação", False, "aluguel ou prestação"), ("🛒", "mercado", False, "mercado"), ("💡", "luz, água, internet", False, "luz"),
                     ("🚌", "transporte", False, "transporte"), ("🎒", "escola", False, "escola")], "Tudo o que sai todo mês")),
      ("dois mil duzentos e quarenta", "M", nu(2240, "A minha vida, por mês", emoji="🧾")),
      ("quatrocentos e quarenta e oito mil", "M", nu(448000, "O meu número de saída", "R$ 2.240 × 200", cor=VERDE, emoji="🏁")),
      ("três mil", "M", ba([("Vida de R$ 3.000", 600000, AMAR), ("Vida de R$ 4.000", 800000, VERM)], "O número de saída"))],
 26: [("^", "C", tiao("P1", 1)), ("Todo janeiro", "M", fr("Os preços sobem.", "Todo *janeiro*, eu refaço o meu número."))],
 27: [("^", "C", tiao("P3", -1)), ("quanto você gasta", "M", fr("Não depende de quanto você *ganha*.", "Depende de quanto você *gasta*.")),
      ("cem reais", "M", nu(20000, "Mais longe da saída", "para cada R$ 100 de conta fixa", cor=VERM, emoji="📌"))],
 28: [("^", "M", deg("marcos", "P03")), ("oito mil e cem", "M", nu(8100, "A vida do Marcos, por mês", emoji="🧾")),
      ("um milhão", "M", nu(1620000, "O número de saída do Marcos", "R$ 8.100 × 200", cor=VERM, emoji="😱")), ("ficou branco", "M", deg("marcos", "P02")),
      ("oitocentos e vinte e quatro mil", "M", ba([("Só a picape", 824000, VERM), ("Todo o resto da vida dele", 796000, AMAR)], "O número do Marcos, por dentro")),
      ("Ela mora", "C", tiao("P4", 1))],
 29: [("^", "C", tiao("P4", -1)), ("O Marcos ganhou", "M", ba([("Antes", 7000, AMAR), ("Depois do aumento", 8400, VERDE)], "O salário do Marcos")),
      ("Um ano depois", "M", rua("marcos", "P01")), ("Agora você entende", "M", fr("A linha de chegada andou *mais rápido* do que ele."))],
 30: [("^", "M", deg("marcos", "P02", "Tião, um milhão e seiscentos? Isso é número de outra vida.", "Tião", "vida")), ("de um pulo", "C", tiao("P2", 1)),
      ("uma conta de cada vez", "M", fr("A saída é *uma conta de cada vez*."))],
 # 5. A regra dos mil
 31: [("^", "M", fr("Os *primeiros R$ 1.000* de todo mês já têm dono.")), ("Não os últimos", "C", tiao("P3", 1)),
      ("antes do mercado", "M", ic([("🛒", "antes do mercado", False, "antes do mercado"), ("💳", "antes da fatura", False, "antes da fatura"), ("🛍️", "antes de qualquer vontade", False, "antes de qualquer")], "No dia em que o salário cai")),
      ("A vida acontece", "C", tiao("P2", -1))],
 32: [("^", "M", cel("Agendar transferência", [("Para: conta do futuro", "R$ 1.000,00", True), ("Quando", "todo dia de pagamento", True), ("Repetir", "sempre", True)], [0])),
      ("outro banco", "M", ic([("🏦", "em outro banco", False, "outro banco"), ("🚫", "sem cartão", False, "sem cartão"), ("🙈", "que você não abre toda hora", False, "não abre")], "A conta do futuro")),
      ("briga do mês", "C", tiao("P1", 1))],
 33: [("^", "C", tiao("P2", 1)),
      ("Fundo Garantidor", "M", nu(250000, "Garantia por CPF em cada instituição", "Fundo Garantidor de Créditos (fgc.org.br); a poupança está na lista", cor=VERDE, emoji="🛡️")),
      ("Não é dinheiro", "C", tiao("P3", -1))],
 34: [("^", "M", fr("*Metade* de todo aumento futuro já tem dono.")),
      ("setecentos", "M", conta("O aumento do Marcos, com a regra", [("Aumento", 1400), ("Para o futuro", -700), ("Para viver melhor", -700)], total="Decidido antes", neutro=True)),
      ("usado, à vista", "C", tiao("P2", -1)), ("virar corrida", "M", fr("Só impedia o aumento *inteiro* de virar corrida."))],
 35: [("^", "M", deg("marcos", "P04", "E quem não tem mil sobrando, Tião? Você mesmo. Você ganha dois mil e oitocentos.", "E quem", "oitocentos")),
      ("E eu contei", "M", PT([GE("tiao", ("P10", None), x=1250)]))],
 36: [("^", "C", tiao("P1", -1)), ("duzentos e oitenta", "M", cel("Dia 5 · transferência", [("Para: conta da reserva", "- 280,00", False)], [0])),
      ("começou de outro jeito", "M", fr("Para quem ganha pouco: juntar os *primeiros mil*")),
      ("quatro meses", "M", ba([("R$ 280 por mês", 4, VERDE), ("R$ 100 por mês", 10, AMAR), ("R$ 50 por mês", 20, VERM)], "Meses até os primeiros R$ 1.000", fmt="num")),
      ("Parece longe", "C", tiao("P3", 1))],
 37: [("^", "M", nu(5, "R$ 1.000 guardados rendem, por mês", "no piso de 0,5%", cor=VERDE, emoji="🌱")), ("O Marcos riu", "M", deg("marcos", "P01")),
      ("não trabalhou", "M", fr("O primeiro dinheiro que você *não trabalhou* para ganhar.")),
      ("pneu furado", "M", fr("Mil reais guardados: o pneu furado *não vira empréstimo*."))],
 38: [("^", "C", tiao("P2", 1)), ("metade dele entra", "M", li(["R$ 50", "1.º aumento", "2.º aumento", "R$ 1.000"], 1, "A regra cresce com você")),
      ("a ordem", "M", fr("O problema nunca foi o salário.", "Foi a *ordem*.")), ("por último", "C", tiao("P3", -1))],
 # 6. Uma conta de cada vez
 39: [("^", "C", tiao("P3", 1)), ("lista de contas", "M", fr("O caminho é uma *lista de contas*.", "Cada uma tem data para cair.")),
      ("abri o meu celular", "M", PT([GE("tiao", ("P02", None), x=1250)])), ("A lista era esta", "M", caiu(-1))],
 40: [("^", "M", caiu(0)), ("quarenta e dois", "M", nu(42, "A conta do celular", "a primeira que cai", emoji="📱")),
      ("nove meses", "M", nu(9, "Para o rendimento pagar o celular", "R$ 8.400 guardados", cor=VERDE, fmt="int", suf=" meses", emoji="✅")),
      ("zero minutos", "M", fr("Você trabalhou *zero minutos* para pagar aquele mês."))],
 41: [("^", "C", tiao("P2", -1)), ("a prova", "M", fr("O boleto pago sozinho é a *prova* de que a saída existe."))],
 42: [("^", "M", caiu(1)), ("duzentos e noventa", "M", nu(290, "Luz, água, gás e internet", emoji="💡")),
      ("quatro anos e dez meses", "M", fr("*4 anos e 10 meses*", "R$ 66.400 guardados")), ("coisa curiosa", "C", tiao("P1", 1)),
      ("quanto isso me empurra", "M", fr("Quanto isso me empurra *para longe da saída*?"))],
 43: [("^", "C", tiao("P4", -1)), ("sete anos e meio", "M", nu(7.5, "Sem nenhuma conta nova cair", "da 2.ª para a 3.ª", cor=VERM, casas=1, fmt="num", suf=" anos", emoji="⏳")),
      ("ano de aperto", "M", ic([("😓", "ano de aperto", False, "ano de aperto"), ("🤒", "ano de doença", False, "ano de doença"), ("🚗", "vontade de sacar tudo", False, "sacar tudo")], "O trecho em que quase todo mundo desiste")),
      ("cansou de esperar", "M", fr("Não porque deu errado.", "Porque *cansou de esperar*."))],
 44: [("^", "C", tiao("P3", 1)), ("o aluguel", "M", caiu(2)),
      ("doze anos e quatro meses", "M", fr("*12 anos e 4 meses*", "R$ 216.400 guardados: celular, contas da casa e o aluguel"))],
 45: [("^", "C", tiao("P1", -1)), ("o teto", "M", fr("O *teto* em cima da sua cabeça está pago.")),
      ("Se o emprego", "M", ic([("🏠", "ninguém te tira de casa", False, "ninguém te tira"), ("✋", "você pode dizer não", False, "dizer não")], "A partir desse mês")),
      ("deixou de ser obrigatória", "M", fr("A corrida deixou de ser *obrigatória*."))],
 46: [("^", "M", caiu(3)), ("a quinta", "M", caiu(4)),
      ("você chega", "M", nu(448000, "Uma vida de R$ 2.240 paga inteira", "em 19 anos e 8 meses", cor=VERDE, emoji="🏁")),
      ("Do seu bolso", "M", ba([("Saiu do seu bolso", 236000, AMAR), ("O dinheiro trabalhou", 212000, VERDE)], "De onde vieram os R$ 448 mil")),
      ("sem contar", "C", tiao("P2", 1))],
 47: [("^", "M", deg("marcos", "P06", "E a minha vida, de oito mil e cem?", "E a minha", "cem")),
      ("quase trinta e sete", "M", nu(37, "Com os mesmos R$ 1.000 por mês", "a vida de R$ 8.100", cor=VERM, fmt="int", suf=" anos", emoji="⏳")),
      ("Contou nos dedos", "M", deg("marcos", "P02", "Setenta e cinco. Eu saio dessa corrida com setenta e cinco anos, Tião?", "Setenta", "Tião")),
      ("A mesma regra", "C", tiao("P3", -1)), ("sem a picape", "M", nu(10, "Sem a picape, a saída chega", "antes", cor=VERDE, fmt="int", suf=" anos", emoji="🛻"))],
 48: [("^", "C", tiao("P2", 1)), ("dois números", "M", ic([("🏁", "o seu número de saída", False, "número de saída"), ("🧾", "a 1.ª conta que o seu dinheiro vai pagar", False, "qual conta")], "Comenta só dois números")),
      ("o que o Marcos fez", "C", tiao("P4", -1)), ("recado rápido", "C", tiao("P2", 1))],
 49: [("^", "C", tiao("P2", -1)), ("FinMoovi", "V", "banco:FM:8-calculadoras/calculadora-juros-compostos__desktop-16-9.mp4"),
      ("sete dias", "M", nu(7, "Dá para testar o FinMoovi", "link na descrição · www.finmoovi.com", cor=VERDE, fmt="int", suf=" dias", emoji="📱"))],
 # 7. O que o Marcos fez
 50: [("^", "M", deg("marcos", "P06")), ("carta do banco", "M", fr("*Parcela da picape*: em atraso", "a carta que ele levava no bolso")),
      ("pegou o celular", "M", cel("Agendado", [("Todo dia 5", "R$ 300,00", True), ("Para: conta do futuro", "", True), ("Repetir", "sempre", True)], [0])),
      ("Mostrou a tela", "M", deg("marcos", "P05", "É tudo o que sobra hoje. Os outros setecentos estão estacionados na minha garagem.", "É tudo", "garagem")),
      ("Foi a primeira vez", "C", tiao("P1", 1))],
 51: [("^", "C", tiao("P4", -1)), ("contrato do condomínio", "M", deg("marcos", "P06")),
      ("um milhão", "M", conta("No verso do contrato", [("A vida de hoje × 200", 1620000), ("O condomínio: R$ 2.800 × 200", 560000)], total="A nova linha de chegada", neutro=True)),
      ("Dobrou o papel", "M", deg("marcos", "P04", "Sábado, eu levo isto para a Sandra.", "Sábado", "Sandra")), ("Caneca velha", "M", foco(*CANECA_D))],
 52: [("^", "M", fr("*Sábado, 10 horas*")), ("Voltou antes", "M", rua("sandra", "P04")), ("O Marcos ficou", "M", rua("marcos", "P07")),
      ("falou baixo", "M", rua("marcos", "P07", "Ela quis assinar. Eu mostrei a conta dos quinhentos e sessenta mil. Ela não fala comigo desde as onze.", "Ela quis", "onze")),
      ("Não sorriu", "M", fr("Não sorriu.", "Mas também *não assinou*."))],
 53: [("^", "M", ponto([P("valeria", 900, 860, 600, ("R1", None))])), ("vendeu a SUV", "M", ponto([GE("valeria", ("P04", None), x=700)], perto=True)),
      ("olhou para os lados", "M", ponto([GE("valeria", ("P09", None), x=700)], perto=True)),
      ("perguntou baixinho", "M", ponto([GE("valeria", ("P10", None), x=700)], [B("Tião, aquela conta que você fez para o Marcos. Multiplica por quanto mesmo? Não é para mim, não. É para uma amiga.", 0, "Tião", "amiga", **ESQ_B)], perto=True))],
 54: [("^", "C", tiao("P3", 1)), ("anotou", "M", ponto([GE("valeria", ("P16", None), x=700)], perto=True)), ("De noite", "M", portao()),
      ("uma pergunta", "M", fr("«*Dá tempo?*»", "um número e uma pergunta, com a letra dela"))],
 55: [("^", "C", tiao("P1", -1)), ("primeira conta", "M", caiu(0)), ("a segunda", "M", caiu(1)), ("muda tudo", "M", caiu(2))],
 # 8. O proximo
 56: [("^", "C", tiao("P4", 1)), ("O meu saldo", "M", cel("Banco · conta do futuro", [("Saldo", "R$ ●●●.●●●,●●", True)], [0])),
      ("O Marcos viu", "M", deg("marcos", "P02")),
      ("Uma semana depois", "M", ponto([P("tiao", 1100, 860, 600, ("R1", None))])), ("portão da Sandra", "M", rua("sandra", "P06")),
      ("Seu Lourival", "M", rua("lourival", "P03"))],
 57: [("^", "M", fr("O bairro soube que o Tião tem *dinheiro*.", "E aí ficou estranho.")), ("esse próximo vídeo", "C", tiao("P2", 1))],
}

# 01/12: o 2.o Short (resumo de novela, fabrica/resumo.py). Os segundos sao do VIDEO-08.mp4 final.
RESUMO_TOPO = "Ganhou *R$ 1.400* de aumento...|e um ano depois pediu|*R$ 100* emprestado|ao *PORTEIRO*!"
RESUMO_EMOJI = "1f92f"
RESUMO_TROCAS = {"mil e quatrocentos reais": "R$ 1.400", "cem reais": "R$ 100"}
RESUMO = [[266.9, 46.2],           # a promoção e o pedido de R$ 100
          [173.6, 180.3],          # a Sandra grita da picape
          [226.3],                 # o Marcos volta sozinho ao meio-dia
          [234.4, 585.4],          # a resposta e a conta que o deixa branco
          [1129.7],                # a volta do condomínio antes do meio-dia
          [1197.6],                # o bilhete embaixo do portão
          [126.9, 1121.4]]                 # a varanda do Tião: corre para o canal
