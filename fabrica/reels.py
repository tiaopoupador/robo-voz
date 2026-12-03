# 25/11/2026 (Ed: «A partir desse já é possivel criar o short, aquele do gancho do inicio que comentamos!»)
# O gancho de cada longo (do 1.º segundo até antes do «Vamos começar?») vira um Short em pé, com o som do próprio longo.
# A tela (frase isca, emoji, faixa correndo, legenda grande, cartão final) vive no fabrica/vertical.py.
# Plano: pesquisa/PLANO-REELS-DO-GANCHO.md. No cenas.py: REELS_TOPO (a frase isca) e REELS_EMOJI (código do emoji).
# Uso: python fabrica/reels.py 05 [--sem-drive]
import importlib, json, os, sys
if "--mesmo-assim" not in sys.argv:  # Ed, 03/12/2026: «só quero diminuir e excluir esse short do gancho»
    raise SystemExit("PARADO: o Short do gancho saiu (Ed, 03/12). De cada longo sai só o RESUMO (fabrica/resumo.py).")
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica import vertical
NN = sys.argv[1]
C = importlib.import_module(f"fabrica.videos.v{NN}.cenas")
W = json.load(open(f"{P}/fabrica/saida/{NN}-palavras.json", encoding="utf-8"))
# 28/11: do 06 em diante a fala 0 e o «No episodio anterior»: o Reels comeca na fala REELS_DE (o gancho de verdade).
# A voz ja vem acelerada (VOZ_RITMO) e o video NAO (RITMO 1.0), entao os tempos da voz servem direto.
if getattr(C, "RITMO", 1.0) != 1.0: raise SystemExit("ERRO: com RITMO (o video inteiro acelerado) os tempos nao batem")
_de = getattr(C, "REELS_DE", 0)
_txt = open(f"{P}/robo-voz/roteiro-{NN}.txt", encoding="utf-8").read().splitlines()
_n0 = sum(len(_txt[k].split()) for k in range(_de))
if _de:  # os numeros viram palavras diferentes na voz: acha as 2 primeiras palavras da fala REELS_DE perto da conta
    _a, _b = [x.strip('.,!?:"«»').lower() for x in _txt[_de].split()[:2]]
    _n0 = next(i for i in range(max(0, _n0 - 30), len(W) - 1) if W[i][2].strip('.,!?:"«»').lower() == _a and W[i + 1][2].strip('.,!?:"«»').lower() == _b)
A = max(0.0, W[_n0][0] - 0.12) if _de else 0.0
W = [[round(w[0] - A, 3), round(w[1] - A, 3), w[2]] for w in W[_n0:]]
fim_i = next(i for i in range(len(W) - 1) if W[i][2].lower().startswith("vamos") and W[i + 1][2].lower().startswith("começar"))
T = W[fim_i - 1][1] + 0.25          # um respiro depois do «...puxa a cadeira.»
OUT = f"{P}/videos-prontos/REELS-{NN}.mp4"
total = vertical.montar(f"{P}/videos-prontos/VIDEO-{NN}.mp4", [(A, A + T)], W[:fim_i], T, getattr(C, "REELS_TOPO", C.TITULO), OUT,
                        emoji=getattr(C, "REELS_EMOJI", "1f631"), pasta=f"{P}/fabrica/saida/_reels-{NN}")
print(f"Reels {NN}: {total:.1f} s -> {OUT}")
if "--sem-drive" not in sys.argv:
    from fabrica import drive
    print("no Drive:", drive.guardar(NN, OUT))
