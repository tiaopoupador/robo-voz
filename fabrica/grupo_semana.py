# 03/12/2026 (Ed: «no team e em compartilhar em grupos»): o pacote da semana do grupo do Facebook
# «Finanças do Dia a Dia: Dicas Para Economizar Dinheiro». O robô não posta em grupo (a Meta fechou a porta em 2024), então
# toda semana vai ao Apexi Team uma tarefa com 7 posts prontos (1 por dia, 19h de Brasília): o Ed agenda os 7 de uma vez em
# «Posts programados» do grupo, e cada passo traz também o texto para compartilhar nos grupos dos outros.
# Mistura: vídeo longo (os que o grupo ainda não recebeu) e as notícias do Plantão que mais deram visualizações na semana.
# Grátis (nada de IA: o texto sai do roteiro e da legenda já aprovados). Uso: python fabrica/grupo_semana.py [AAAA-MM-DD] [--ensaio]
import datetime as dt, glob, json, os, re, sys, urllib.parse, urllib.request
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica.google import chaves
GRUPO = "https://www.facebook.com/groups/1889762912384917"
HORA = "19:00"   # Brasília (22h em Lisboa no inverno europeu)
ENSAIO = "--ensaio" in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith("--")]
INI = dt.date.fromisoformat(args[0]) if args else dt.date.today() + dt.timedelta(days=1)
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
RV = P + "/robo-voz" if os.path.isdir(P + "/robo-voz/plantao") else P   # no PC o robo-voz é uma pasta; na nuvem é a raiz
# os dados vivem no robo-voz, para a nuvem (grupo.yml, toda quinta) ler e gravar
JA = f"{RV}/redes/grupo-facebook/ja-postados.json"
LONGOS = f"{RV}/redes/grupo-facebook/longos.json"   # o PC escreve (publicar.py chama --so-longos); a nuvem só lê
ja = json.load(open(JA, encoding="utf-8")) if os.path.exists(JA) else []

def yt_token():
    c = chaves(); d = urllib.parse.urlencode({"client_id": c["YT_ID"], "client_secret": c["YT_SEGREDO"], "refresh_token": c["YT_TOKEN"],
                                              "grant_type": "refresh_token"}).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d))["access_token"]

def views(ids, tok):
    out = {}
    for k in range(0, len(ids), 50):
        u = "https://www.googleapis.com/youtube/v3/videos?part=statistics,status&id=" + ",".join(ids[k:k + 50])
        for v in json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"Authorization": "Bearer " + tok})))["items"]:
            if v["status"]["privacyStatus"] == "public": out[v["id"]] = int(v["statistics"].get("viewCount", 0))
    return out

# 1. os vídeos longos que o grupo ainda não recebeu (do mais novo para o mais velho)
if glob.glob(f"{P}/capas/video-*/publicado.json"):   # no PC: refaz a lista a partir do que foi publicado
    from fabrica import divulgar
    lista = []
    for f in sorted(glob.glob(f"{P}/capas/video-*/publicado.json"), reverse=True):
        NN = re.search(r"video-(\d+)", f)[1]; pub = json.load(open(f, encoding="utf-8"))
        if int(NN) < 3: continue
        try: g = divulgar.com_numeros(NN, divulgar.gancho(NN))
        except Exception: continue
        lista.append({"nn": NN, "id": pub["id"], "tipo": "longo", "nome": pub["titulo"], "url": pub["url"],
                      "corpo": f"{g}\n\nContei a história inteira neste vídeo, sem enrolação:\n\n«{pub['titulo']}»"})
    os.makedirs(os.path.dirname(LONGOS), exist_ok=True)
    json.dump(lista, open(LONGOS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if "--so-longos" in sys.argv: sys.exit(f"longos do grupo: {len(lista)} -> {LONGOS}")
longos = [x for x in json.load(open(LONGOS, encoding="utf-8")) if x["id"] not in ja]
# 2. as notícias do Plantão dos últimos 7 dias, das mais vistas para as menos
noticias = []
for f in sorted(glob.glob(f"{RV}/plantao/fila-2*-entregue.json"))[-7:]:
    fila = json.load(open(f.replace("-entregue", ""), encoding="utf-8"))
    _e = json.load(open(f, encoding="utf-8")); ent = {s["id"]: s for s in (_e if isinstance(_e, list) else _e.get("shorts", []))}
    for s in fila.get("shorts", []):
        y = (ent.get(s["id"], {}).get("redes", {}) or {}).get("youtube", "")
        m = re.search(r"shorts/([\w-]{11})", y)
        if not m or m[1] in ja: continue
        leg = re.split(r"\n\s*\n", s.get("legenda", ""))
        corpo = "\n\n".join(p for p in leg if not re.search(r"https?://|#|link", p, re.I))[:700].strip()
        noticias.append({"id": m[1], "tipo": "noticia", "nome": s["titulo_curto"], "url": f"https://youtube.com/shorts/{m[1]}", "corpo": corpo})
tok = yt_token(); vis = views([x["id"] for x in longos + noticias], tok)
longos = [x for x in longos if x["id"] in vis]
noticias = sorted([x for x in noticias if x["id"] in vis], key=lambda x: -vis[x["id"]])
# 3. 7 dias, alternando longo e notícia (o que faltar de um lado, o outro completa)
ordem, li, ni = [], 0, 0
for d in range(7):
    quer_longo = d % 2 == 0
    if (quer_longo and li < len(longos)) or ni >= len(noticias):
        if li < len(longos): ordem.append(longos[li]); li += 1
    elif ni < len(noticias): ordem.append(noticias[ni]); ni += 1
if not ordem: print("nada novo para o grupo esta semana"); sys.exit(0)
passos, md = [], []
for k, x in enumerate(ordem):
    dia = INI + dt.timedelta(days=k)
    quando = f"{DIAS[dia.weekday()]} {dia:%d/%m}, às {HORA[:2]}h de Brasília"
    post = f"{x['corpo']}\n\n▶️ {x['url']}"
    outros = f"{x['corpo']}\n\nO link está nos comentários 👇"
    fecho = "" if re.search(r"coment", x["corpo"], re.I) else ("\n\nE você, já passou por isso? Conta aqui embaixo." if x["tipo"] == "longo" else "\n\nIsso mexe com o seu bolso? Conta aqui embaixo.")
    passos.append({"codigo": f"grupo-{dia.isoformat()}",
                   "texto": f"{k + 1} de {len(ordem)} · {quando} · {'🎬 vídeo' if x['tipo'] == 'longo' else '📰 notícia'}: {x['nome']}\n"
                            f"No grupo: «Escrever algo», cole o Post, clique no relógio 🕒 e agende para {quando}. Depois, se quiser, cole o 2.º texto nos outros grupos.",
                   "copias": [{"rotulo": "📝 Post do nosso grupo", "texto": post + fecho},
                              {"rotulo": "🔁 Para outros grupos (sem link)", "texto": outros},
                              {"rotulo": "🔗 Link (1.º comentário nos outros grupos)", "texto": x["url"]}],
                   "links": [{"rotulo": "👥 Abrir o nosso grupo", "url": GRUPO}]})
    md += [f"## {quando} · {x['nome']} ({vis.get(x['id'], 0)} views)", post + fecho, ""]
print("\n".join(md))
if ENSAIO: print("(ensaio: nada enviado)"); sys.exit(0)
from fabrica import team
r = team.mandar({"chave_unica": f"tiao-grupo-{INI.isoformat()}", "tipo": "grupo-da-semana", "projeto": "Tião Poupador",
                 "titulo": f"Grupo do Facebook: 7 posts de {INI:%d/%m} a {INI + dt.timedelta(days=6):%d/%m} (agendar de uma vez)",
                 "descricao": "Uma sentada de 10 minutos: cada passo é 1 post. No grupo «Finanças do Dia a Dia», cole o texto, clique no relógio e "
                              "agende para o dia e a hora do passo. O 2.º texto de cada passo serve para os grupos dos outros (sem link; o link vai no "
                              "1.º comentário, porque muitos grupos apagam post com link).",
                 "prazo": f"{INI.isoformat()}T12:00:00-03:00", "passos": passos})
print("Team:", r.get("criada"), r.get("url"))
json.dump(ja + [x["id"] for x in ordem], open(JA, "w", encoding="utf-8"), ensure_ascii=False)
