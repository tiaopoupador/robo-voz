# Cenas do video 16 MODELADO (longo so motion: O Tiao Pediu Demissao e o Bairro Achou Que Ele Quebrou).
# Roteiro: roteiros/16-pediu-demissao.md. 10/12/2026: modelo Tuco Investe «Voce Escapou da Corrida dos Ratos e Ninguem Percebeu
# (Veja Como)», 572 mil views (ficha 16-preparo.md); o modelo da agenda (Dark Ledger KVOECfw57_g) saiu do ar.
# A turma entra por codigo sobre fundos VAZIOS (Cloudflare gratis, IMG "cf"); as cenas com gente e as capas saem da Manus.
# O cartao de ponto que soma as horas nao pagas e as contas sao motion.
# Parte 1 (antes da voz): capas, fundos, pedidos e textos do YouTube. A parte 2 (L, fala a fala) entra depois da voz.
from fabrica.kit import *
from fabrica.videos.v05.cenas import (P, B, T, VE, TI, GE, DE, dom_larga, dom_perto, ponto, noite_larga, noite_perto, foco, cel, conta, CANECA_D)
from fabrica.videos.v09.cenas import IMG as _I9, VAZIO
from fabrica.videos.v11.cenas import JOVEM
from fabrica.videos.v13.cenas import IMG as _I13, HENRIQUE, GILMAR
from fabrica.videos.v14.cenas import FABIANO
from fabrica.videos.v15.cenas import IMG as _I15

IMG = {k: _I9[k] for k in ("portaria", "rua-tiao", "mercadinho")}
IMG["quadro-aviso"] = _I13["quadro-aviso"]
IMG["sala-sindico"] = _I15["sala-sindico"]
IMG["garagem-noite"] = ("cf", "", "Night, the underground garage of an elegant apartment building: all the lights ON, rows of parked cars, nobody "
                        "around, an empty staircase also fully lit." + VAZIO)
IMG["onibus"] = ("cf", "", "Dawn, inside a crowded city bus in Brazil: standing passengers holding the bars, tired faces seen from behind, "
                 "the window showing the dark city waking up." + VAZIO)
IMG["cozinha-tiao"] = ("cf", "", "Sunday night, a small simple kitchen of a modest Brazilian house: a small table with a smartphone with a glowing "
                       "screen, a white chipped mug, a sheet of paper, a cloth coffee strainer on the stove." + VAZIO)
IMG["portao-tiao"] = ("cf", "", "Late afternoon, the small iron gate of a simple one-story house in a colorful Brazilian residential street, "
                      "a small porch with a plastic chair, warm light." + VAZIO)
SINDICO = ("Seu Aurelio, the building manager: Brazilian man about 60, light skin, white hair, glasses, a beige cardigan over a "
           "white shirt")
JOAQUIM = "Seu Joaquim, an old doorman: thin Brazilian man about 65, dark skin, white mustache, a navy doorman uniform, a slightly bent back"
_T = "tiao-ficha-oficial.jpg"
_V = "valeria-ficha-a.jpg + tiao-ficha-oficial.jpg"
_S = "sandra-neutra.jpg"
_J = "jessica-ficha.jpg + tiao-ficha-oficial.jpg"
_C = "cida-ficha.jpg"
IMG.update({
 "meta-carta":          ("meta", _T, "cf:sala-sindico"),
 "meta-joaquim":        ("meta", _T, "cf:portaria"),
 "meta-sensores-nao":   ("meta", _T, "cf:portaria"),
 "meta-gilmar-chao":    ("meta", "nenhuma", "cf:portaria"),
 "meta-papel":          ("meta", _T, "cf:sala-sindico"),
 "meta-boato":          ("meta", _S, "cf:mercadinho"),
 "meta-valeria-50":     ("meta", _V, "cf:portao-tiao"),
 "meta-moradores":      ("meta", "nenhuma", "cf:sala-sindico"),
 "meta-rasga":          ("meta", _T, "cf:portaria"),
 "meta-sensor":         ("meta", _T, "cf:garagem-noite"),
 "meta-cida-janela":    ("meta", _C, "cf:rua-tiao"),
 "meta-jessica-portao": ("meta", _J, "cf:portao-tiao"),
})
PEDIDO = {
 "meta-carta": f"7 a.m., a small office of an elegant apartment building. Tiao (the man from the reference, in his doorman uniform) places "
               f"a clear plastic folder with one printed sheet on the desk. Behind the desk, {SINDICO}, slowly takes off his glasses, "
               "shocked. No readable text.",
 "meta-joaquim": f"Twelve years ago, warm nostalgic faded light, the marble lobby of an elegant building. {JOVEM}, now in a doorman uniform "
                 f"two sizes too big. Next to him, {JOAQUIM}, teaching him with a finger raised, kind but tired. No readable text.",
 "meta-sensores-nao": f"A corridor of an elegant building. Tiao (the man from the reference, mustard polo) holds out a sheet of paper with a "
                      f"budget; {SINDICO}, walks past toward the elevator without stopping, waving the paper away with one hand. "
                      "No readable text.",
 "meta-gilmar-chao": f"4 a.m., the lobby of an elegant building, dim light, a small radio glowing on the counter. {GILMAR}, lies "
                     "unconscious on the floor next to an overturned chair; a resident with a suitcase, just arrived, kneels beside him "
                     "calling for help on his phone. No readable text, no blood.",
 "meta-papel": f"The small office of the building manager. {SINDICO}, leans back in his chair with crossed arms, smug, a sheet of paper and "
               "a pen pushed across the desk; Tiao (the man from the reference, mustard polo) stands reading the paper, serious, "
               "frowning. No readable text.",
 "meta-boato": "A small simple neighborhood grocery store queue in Brazil: Sandra (the woman from the reference) talks animatedly, hand "
               "near her mouth as if telling a secret, to two neighbor women in the queue who react with open mouths. No readable text.",
 "meta-valeria-50": "Late afternoon at the small iron gate of a simple house. Valeria (the woman from the reference) stands outside the "
                    "gate, embarrassed but kind, holding out a folded fifty reais banknote; Tiao (the man from the second reference, "
                    "mustard polo) laughs with a hand on his chest, refusing it gently. Warm golden light. No readable text.",
 "meta-moradores": f"The door of the building manager's office. {HENRIQUE.replace('smartphone squeezed in his hand', 'calm face')}, and "
                   f"{FABIANO.replace('an SUV key in his hand', 'holding a condominium bill')}, stand at the open door talking seriously "
                   f"to {SINDICO}, who listens from his desk, uncomfortable. No readable text.",
 "meta-rasga": f"9 p.m., the lobby counter of an elegant building. {SINDICO}, WITHOUT glasses, tired, tears a sheet of paper in two in "
               "front of Tiao (the man from the reference, doorman uniform), who stands behind the counter holding a white chipped "
               "mug, surprised and calm. No readable text.",
 "meta-sensor": f"The garage of an elegant building, daytime. An electrician on a ladder installs a small white motion sensor on the "
                f"ceiling; below, {SINDICO}, looks up and then turns to Tiao (the man from the reference, doorman uniform), awkward, "
                "almost smiling. No readable text.",
 "meta-cida-janela": "A colorful Brazilian residential street. Dona Cida (the old lady from the reference) at her window, looking over her "
                     "glasses with a small knowing smile at someone walking on the sidewalk below. No readable text.",
 "meta-jessica-portao": "10 p.m., the small iron gate of a simple house, a single yellow lamp. Jessica (the young woman from the first "
                        "reference) stands outside with red eyes, holding three credit card bills and an opened letter, stretching the "
                        "letter toward Tiao (the man from the second reference, t-shirt and shorts), who has just opened the gate, worried. "
                        "No readable text.",
}
VAZIOS = set()
NOMES = {}
TITULO = "O Tião Pediu Demissão e o Bairro Achou Que Ele Quebrou"
MODELO = {"id": "cuRhNlfM62Q", "canal": "@tucoinveste", "vezes": 0}
RITMO = 1.0
VOZ_RITMO = 1.15  # so a voz (premium.md 5)
CAPA_TEXTO = "ELE SAIU"
CAPA_LETRAS = {"A": ("ELE SAIU", "SAIU", "amarelo"), "B": ("PEDIU DEMISSÃO? QUEBROU?", "QUEBROU?", "vermelho"),
               "C": ("O PAPEL QUE EU NÃO ASSINEI", "NÃO ASSINEI", "vermelho"), "D": ("20 MESES DE LIBERDADE", "20 MESES", "verde")}
VINHETA = 2  # a vinheta entra depois da fala 2 («Vamos começar?»)
REELS_DE = 0
REELS_TOPO = "O porteiro pôs a|*CARTA DE DEMISSÃO*|na mesa, e a rua|achou que ele *QUEBROU*!"
REELS_EMOJI = "1f631"
PUBLICA = "2026-12-26 17:00"
PUBLICA_TXT = "sábado, 26/12, às 17h (Brasília, 20h em Lisboa)"
PRAZO = "quinta, 24/12 (o robô faz as imagens sozinho)"
PRAZO_ISO = "2026-12-24T22:00:00-03:00"
# Modelagem: a capa A tem a MESMA composicao do modelo (o heroi calmo numa varanda alta a DIREITA, de caneca na mao, olhando para
# baixo; a ESQUERDA e embaixo, a rua cheia: onibus lotado, transito, gente correndo atrasada; o texto curto em cima, com seta para ele).
CAPA = (_T, "Flat 2D cartoon. RIGHT third: Tiao (mustard polo) leaning calmly on the railing of a small simple balcony of a modest house, "
            "holding a white chipped mug, a relaxed half smile, looking down. LEFT and BOTTOM: a busy Brazilian city street at 7 a.m., a "
            "packed bus, traffic jam, stressed workers running late with backpacks and briefcases. Leave the TOP-CENTER area empty (sky) "
            "for the title text.", "varanda-e-rua")
CAPAS_TESTE = [
    (_T, f"TENSION mood, cold office light. {SINDICO}, takes off his glasses, shocked, behind a desk; Tiao (doorman uniform) places a "
         "clear plastic folder on the desk, calm. Leave the top third empty for the title text.", "carta-na-mesa"),
    (_V, "Warm golden light at a small iron gate: Valeria (the woman from the first reference) holds out a folded fifty reais banknote; "
         "Tiao (the man from the second reference, mustard polo) laughs, refusing. Neighbors peek from windows behind. Leave the top "
         "third empty for the title text.", "cinquenta-no-portao"),
    (_T, "MONEY mood, green and gold. Tiao (mustard polo) holds a sheet of paper torn in two, one half in each hand, a confident half "
         "smile. Leave the top third empty for the title text.", "papel-rasgado"),
]
DESC = ("Segunda-feira, sete da manhã: depois de doze anos no mesmo prédio, o Tião pôs a carta de demissão na mesa do síndico. Na quinta, "
        "a rua inteira dizia que ele tinha quebrado, e a Valéria apareceu no portão com uma nota de cinquenta reais.\n\n"
        "Neste vídeo: por que um porteiro de R$ 2.800 pede as contas, o papel de banco de horas sem data (CLT, art. 59: até duas horas "
        "extras por dia, 50% a mais, compensação em até seis meses), o que se perde ao pedir demissão (FGTS, Lei 8.036 art. 20; "
        "seguro-desemprego, Lei 7.998 art. 3º; aviso de 30 dias), o artigo 489 da CLT (voltar atrás no aviso), os 66 dias do hábito "
        "(Lally, 2010) e o estudo da Science sobre dinheiro e cabeça (2013). Não é orientação jurídica: na dúvida, procure o seu "
        "sindicato ou um advogado trabalhista.")
TAGS = ["pedir demissão", "pedido de demissão direitos", "banco de horas", "hora extra", "aviso prévio", "FGTS pedido de demissão",
        "reserva de emergência", "liberdade financeira", "porteiro", "educação financeira", "Tião Poupador", "história de dinheiro"]
PERGUNTA = "Qual papel você já assinou com medo de não ter para onde ir?"
GIF = "foto"
