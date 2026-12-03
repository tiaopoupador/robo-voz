# 03/12/2026 (Ed: «o que podemos fazer pra que ele mostre isso ainda mais?» / «pode»): textos prontos para colar em grupos do
# Facebook e do WhatsApp nas primeiras horas de cada vídeo longo. Gente de verdade do Brasil assistindo cedo ensina ao YouTube
# para quem mostrar o vídeo (o canal tem poucos inscritos, então o YouTube não tem com quem testar).
# Grátis: o texto sai do próprio roteiro (o gancho já escrito e aprovado), sem IA.
# Uso: python fabrica/divulgar.py NN [NN ...]   -> capas/video-NN/DIVULGAR.txt e uma cópia no Drive (robo/video-NN)
import importlib, json, os, re, shutil, sys
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
DRIVE = "G:/Meu Drive/Tiao Poupador/robo"
FRASE = r".+?[.!?](?=\s|$)"   # o ponto de «R$ 1.400» não fecha frase

def gancho(NN):
    """as 2 primeiras frases do gancho (a 1.ª fala que não é o «No episódio anterior»), com os números em algarismos da legenda"""
    falas = [l for l in open(f"{P}/robo-voz/roteiro-{NN}.txt", encoding="utf-8").read().splitlines() if l.strip()]
    f = next(x for x in falas if not re.match(r"(E )?no episódio anterior", x, re.I))
    frases = re.findall(FRASE, f)
    return " ".join(x.strip() for x in frases[:2])

def com_numeros(NN, txt):
    """troca o número por extenso pelo jeito da legenda (o idiomas.py e o montar.py já guardam o texto com algarismos)"""
    try:
        leg = open(f"{P}/fabrica/saida/{NN}-legenda-pt-BR.srt", encoding="utf-8").read()
        blocos = [b.split("\n", 2)[-1].replace("\n", " ") for b in leg.strip().split("\n\n")]
        corrido = " ".join(blocos)
        ini = " ".join(txt.split()[:2])
        i = corrido.find(ini)
        if i >= 0:
            n = len(re.findall(FRASE, txt))
            pedaco = re.findall(FRASE, corrido[i:])[:n]
            if pedaco: return " ".join(x.strip() for x in pedaco)
    except Exception: pass
    return txt

def textos(NN):
    C = importlib.import_module(f"fabrica.videos.v{NN}.cenas")
    pub = json.load(open(f"{P}/capas/video-{NN}/publicado.json", encoding="utf-8"))
    g = com_numeros(NN, gancho(NN)); t = C.TITULO; u = pub["url"]
    face = (f"{g}\n\n"
            f"Contei a história inteira neste vídeo, com o que dá para aprender com ela, sem enrolação e sem vender curso:\n\n«{t}»\n{u}\n\n"
            f"Se já passou por algo parecido, conta aqui embaixo que eu respondo.")
    zap = f"{g}\n\n«{t}»\n{u}"
    return (f"VÍDEO: {t}\nLINK: {u}\n\n"
            f"══ 1) GRUPO DO FACEBOOK (copie daqui até o fim do bloco) ══\n\n{face}\n\n"
            f"══ 2) WHATSAPP (mais curto) ══\n\n{zap}\n")

if __name__ == "__main__":
  for NN in sys.argv[1:]:
      out = f"{P}/capas/video-{NN}/DIVULGAR.txt"
      open(out, "w", encoding="utf-8").write(textos(NN))
      from fabrica import drive
      print(f"{NN}: {drive.guardar(NN, out)}")
