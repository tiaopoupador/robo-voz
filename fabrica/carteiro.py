# 25/11/2026: o carteiro do Tião. Entrega cada Short pronto às 6 redes, cada uma no seu minuto (Ed: «esses q ja estao prontos pode
# comecar hoje!»). Modelo: o carteiro do FinMoovi (FINMOOVI/blog-finmoovi/src/scripts/multipost/entregar.js), com o que lá foi MEDIDO:
#  - YouTube: direto pela API do canal (Ed: «o do youtube nao precisa passar pelo multipost»), agendado (privado + publishAt);
#  - as outras redes: API pública do Multipost (perfil Tião Poupador, chave MULTIPOST_TIAO, crua no Authorization), uma chamada por
#    rede porque a data vale para o pedido inteiro;
#  - Instagram: post_type «post» (o vídeo em pé vira Reel); Facebook: «post»;
#  - TikTok (via Zernio): title até 90, description com a legenda, DIRECT_POST (UPLOAD vira rascunho sem legenda), público,
#    brand_content desligado, video_made_with_ai true (a voz é sintetizada: é a declaração honesta);
#  - Pinterest: o quadro é PERGUNTADO ao servidor a cada vez (o número muda se a conta for reconectada); vídeo 1.º, capa depois;
#  - Bluesky: NÃO leva vídeo (defeito do Multipost, medido no FinMoovi): vai a capa com o texto e o link do Short no YouTube.
# Uso: python fabrica/carteiro.py plantao/fila-AAAA-MM-DD.json [--ensaio]
import datetime as dt, json, os, subprocess, sys, time, urllib.parse
import requests
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica.google import token as yt_token
env = dict(l.strip().split("=", 1) for l in open(P + "/acessos.env", encoding="utf-8") if "=" in l and not l.startswith("#")) \
    if os.path.exists(P + "/acessos.env") else {}
K = os.environ.get("MULTIPOST_TIAO") or env["MULTIPOST_TIAO"]
API = "https://multipost.help4desk.com/api/public/v1"
BR = dt.timezone(dt.timedelta(hours=-3))
ENSAIO = "--ensaio" in sys.argv
FILA = json.load(open(sys.argv[1], encoding="utf-8"))
# minutos depois do YouTube em que cada rede sai (horas desiguais: tudo no mesmo minuto é a assinatura de um robô)
ATRASO = {"instagram": 2, "facebook": 5, "zernio-tiktok": 9, "pinterest": 13, "bluesky": 17}
STORY = {"instagram": 4, "facebook": 7}   # o Story, minutos depois do Reel da mesma rede
SO_STORIES = "--so-stories" in sys.argv    # só os Stories (para Shorts já entregues: não sobe ao YouTube nem repete as redes)

def dur_de(v):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]).decode())

def corte_59(v):
    c = os.path.splitext(v)[0] + "-story59.mp4"
    if not os.path.exists(c):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-t", "59", "-vf", "fade=t=out:st=58.3:d=0.7", "-af", "afade=t=out:st=58.3:d=0.7",
                        "-c:v", "libx264", "-crf", "21", "-preset", "fast", "-c:a", "aac", "-movflags", "+faststart", c], check=True)
    return c

def mp(metodo, caminho, **kw):
    r = requests.request(metodo, API + caminho, headers={"Authorization": K, **kw.pop("headers", {})}, timeout=600, **kw)
    if not r.ok: raise RuntimeError(f"Multipost {caminho}: {r.status_code} {r.text[:300]}")
    return r.json()

def subir_youtube(s, quando):
    tok = yt_token(); tam = os.path.getsize(s["video"])
    meta = {"snippet": {"title": s["titulo_yt"], "description": s["descricao_yt"], "tags": s.get("tags", []), "categoryId": "27",
                        "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
            "status": {"privacyStatus": "private", "publishAt": quando.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                       "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    ini = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json=meta,
                        headers={"Authorization": "Bearer " + tok, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(tam)}, timeout=120)
    if not ini.ok: raise RuntimeError(f"YouTube: {ini.status_code} {ini.text[:300]}")
    with open(s["video"], "rb") as f:
        r = requests.put(ini.headers["Location"], data=f, headers={"Authorization": "Bearer " + tok, "Content-Type": "video/mp4"}, timeout=1800)
    if not r.ok: raise RuntimeError(f"YouTube envio: {r.status_code} {r.text[:300]}")
    return r.json()["id"]

def capa_de(video):
    """a capa em pé: o 1.º quadro do Short (26/11: já sai inteiro, com a manchete toda, sem legenda pela metade)"""
    c = os.path.splitext(video)[0] + "-capa.jpg"
    if not os.path.exists(c):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0", "-i", video, "-frames:v", "1", "-q:v", "3", c], check=True)
    return c

def subir_midia(arq, tipo):
    with open(arq, "rb") as f:
        return mp("POST", "/upload", files={"file": (os.path.basename(arq), f, tipo)})

canais = {c["identifier"] if "identifier" in c else c.get("providerIdentifier"): c for c in mp("GET", "/integrations")}
relatorio = []
# 09/12 (Ed: «sim»): com o GitHub atrasado, os Shorts das 8h e das 12h saíram às 17h42 e 18h30, colados (um rouba a vez do outro).
# Agora cada Short fica a pelo menos 3 h do anterior (também dos do dia de antes) e nada sai de madrugada (23h às 7h vai para as 7h).
INTERVALO = dt.timedelta(hours=3)
ultimo = None
for _f in sorted(__import__("glob").glob(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "fila-2*-entregue.json")))[-2:]:
    _e = json.load(open(_f, encoding="utf-8"))
    for _l in (_e if isinstance(_e, list) else []):
        try:
            _q = dt.datetime.fromisoformat(_l["quando"])
            if (_l.get("redes") or {}).get("youtube") and (ultimo is None or _q > ultimo): ultimo = _q
        except Exception: pass
def acordado(q):
    if q.hour >= 23: q = (q + dt.timedelta(days=1)).replace(hour=7, minute=0)
    elif q.hour < 7: q = q.replace(hour=7, minute=0)
    return q
for s in FILA["shorts"]:
    quando = dt.datetime.fromisoformat(s["quando"]).replace(tzinfo=BR)
    # 26/11 (robô na nuvem): se a hora marcada já passou ou está em cima, sai 20 minutos depois de agora (o YouTube recusa hora passada)
    if not s.get("youtube_id") and quando < dt.datetime.now(BR) + dt.timedelta(minutes=20):
        quando = (dt.datetime.now(BR) + dt.timedelta(minutes=20)).replace(second=0, microsecond=0)
    if not s.get("youtube_id") and not SO_STORIES:
        if ultimo and quando < ultimo + INTERVALO: quando = (ultimo + INTERVALO).astimezone(BR).replace(second=0, microsecond=0)
        quando = acordado(quando); ultimo = quando
    print(f"\n== {s['id']} · {quando:%d/%m %H:%M} (Brasília)")
    # 09/12 (Ed: «sim» ao teste do celular): o Short marcado em plantao/teste-celular.json NÃO sobe pelo robô.
    # Vai para o Drive com o texto, e o Ed recebe um e-mail para postar pelo celular na hora dele. Os outros saem normais.
    _tc = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "teste-celular.json")
    _tc = json.load(open(_tc, encoding="utf-8")) if os.path.exists(_tc) else {}
    if _tc.get("dia") == FILA.get("dia") and FILA["shorts"].index(s) + 1 == _tc.get("posicao") and not s.get("youtube_id"):
        print("  TESTE DO CELULAR: este o Ed posta à mão")
        if ENSAIO: continue
        from fabrica import drive, correio
        txt = os.path.splitext(s["video"])[0] + "-TEXTO-PARA-O-CELULAR.txt"
        open(txt, "w", encoding="utf-8").write(f"TÍTULO (copie):\n{s['titulo_yt']}\n\nDESCRIÇÃO (copie):\n{s['descricao_yt']}\n")
        lv = drive.guardar_em(f"plantao/{FILA['dia']}", s["video"]); lt = drive.guardar_em(f"plantao/{FILA['dia']}", txt)
        lis = quando.astimezone(dt.timezone(dt.timedelta(hours=0)))
        correio.enviar("🧪 Tião: o Short do teste do celular está pronto", "\n".join([
            "# O Short do teste do celular", "",
            f"**Poste às {quando:%H:%M} de Brasília ({lis:%H:%M} em Lisboa), hoje {quando:%d/%m}.** O robô deixou essa hora livre para ele.", "",
            f"1. No celular, abra o vídeo no Drive e baixe: {lv}",
            f"2. Abra o texto e copie o título e a descrição: {lt}",
            "3. No app do YouTube: botão **+**, **Enviar um vídeo**, escolha o vídeo baixado.",
            "4. Cole o título e a descrição. Público: **Público**. Não é conteúdo para crianças. Publicar.", "",
            "Depois de 3 dias eu comparo com os Shorts que o robô postou no mesmo dia.",
            ]))
        relatorio.append({"id": s["id"], "quando": quando.isoformat(), "redes": {"youtube": "TESTE: o Ed posta pelo celular"}}); continue
    if ENSAIO: print("  ensaio: nada enviado"); continue
    linha = {"id": s["id"], "quando": quando.isoformat(), "redes": {}}
    # 1. YouTube
    try:
        vid = s.get("youtube_id") or (None if SO_STORIES else subir_youtube(s, quando)); s["youtube_id"] = vid
        if not vid: raise RuntimeError("sem youtube_id")
        linha["redes"]["youtube"] = f"https://youtube.com/shorts/{vid}"; print("  YouTube:", linha["redes"]["youtube"])
    except Exception as e:
        linha["redes"]["youtube"] = f"FALHOU: {e}"; print("  YouTube FALHOU:", e)
    link_short = linha["redes"]["youtube"] if linha["redes"]["youtube"].startswith("http") else s.get("link", "https://www.youtube.com/@tiaopoupador")
    # 2. as outras redes, pelo Multipost
    try:
        video = subir_midia(s["video"], "video/mp4"); capa = None if SO_STORIES else subir_midia(capa_de(s["video"]), "image/jpeg")
    except Exception as e:
        print("  Multipost: o envio do arquivo falhou:", e); linha["redes"]["multipost"] = f"FALHOU: {e}"; relatorio.append(linha); continue
    # 25/11 (Ed: «nao postou no stories do facebook?», «nem no stories do instagram?»): o mesmo vídeo vai também ao Story do
    # Instagram e do Facebook, minutos depois do Reel (como no FinMoovi). O Story tem teto de 60 s (regra da Meta): Short mais
    # comprido vai cortado nos primeiros 59 s (o gancho inteiro), com um fade no fim. Só o Instagram e o Facebook aceitam «story».
    story = video if dur_de(s["video"]) <= 60 else subir_midia(corte_59(s["video"]), "video/mp4")
    for rede, atraso in STORY.items():
        c = canais.get(rede)
        if not c: continue
        hora = max(quando + dt.timedelta(minutes=atraso), dt.datetime.now(BR) + dt.timedelta(minutes=3))
        corpo = {"type": "schedule", "date": hora.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"), "shortLink": False, "tags": [],
                 "posts": [{"integration": {"id": c["id"]}, "value": [{"content": "", "image": [{"id": story["id"], "path": story["path"]}]}],
                            "settings": {"__type": rede, "post_type": "story"}}]}
        try: mp("POST", "/posts", json=corpo); linha["redes"][rede + "-story"] = f"agendado {hora:%H:%M}"
        except Exception as e: linha["redes"][rede + "-story"] = f"FALHOU: {e}"
        print(f"  {rede} story: {linha['redes'][rede + '-story']}")
    if SO_STORIES: relatorio.append(linha); continue
    for rede, atraso in ATRASO.items():
        c = canais.get(rede)
        if not c: linha["redes"][rede] = "sem canal"; continue
        legenda = s["legenda"]
        midias = [video]
        if rede == "instagram": cfg = {"__type": "instagram", "post_type": "post"}
        elif rede == "facebook": cfg = {"__type": "facebook", "post_type": "post"}
        elif rede == "zernio-tiktok":
            cfg = {"__type": rede, "title": s["titulo_curto"][:90], "description": legenda, "content": legenda, "privacy_level": "PUBLIC_TO_EVERYONE",
                   "duet": False, "stitch": False, "comment": True, "autoAddMusic": "no", "brand_content_toggle": False, "brand_organic_toggle": False,
                   "video_made_with_ai": True, "content_posting_method": "DIRECT_POST"}
        elif rede == "pinterest":
            quadros = mp("POST", f"/integration-trigger/{c['id']}", json={"methodName": "boards", "data": {}}).get("output", [])
            q = next((b for b in quadros if s.get("quadro", "").lower()[:12] in b["name"].lower()), quadros[0] if quadros else None)
            if not q: linha["redes"][rede] = "FALHOU: sem quadro"; continue
            cfg = {"__type": "pinterest", "board": q["id"], "title": s["titulo_curto"][:95], "link": s.get("link_pin", link_short)}
            midias = [video, capa]   # vídeo 1.º, capa depois (medido no FinMoovi)
        elif rede == "bluesky":
            cfg = {"__type": "bluesky"}; midias = [capa]; legenda = s["legenda_curta"] + "\n\n▶️ " + link_short   # Bluesky não publica vídeo
        else: continue
        conteudo = "".join(f"<p>{l}</p>" if l else "<p></p>" for l in legenda.split("\n"))
        corpo = {"type": "schedule", "date": (quando + dt.timedelta(minutes=atraso)).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                 "shortLink": False, "tags": [],
                 "posts": [{"integration": {"id": c["id"]}, "value": [{"content": conteudo, "image": [{"id": m["id"], "path": m["path"]} for m in midias]}], "settings": cfg}]}
        try:
            mp("POST", "/posts", json=corpo); linha["redes"][rede] = f"agendado {quando + dt.timedelta(minutes=atraso):%H:%M}"
        except Exception as e:
            linha["redes"][rede] = f"FALHOU: {e}"
        print(f"  {rede}: {linha['redes'][rede]}")
        time.sleep(1)
    relatorio.append(linha)
json.dump(FILA, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)   # guarda o youtube_id (não sobe duas vezes)
out = os.path.splitext(sys.argv[1])[0] + ("-stories" if SO_STORIES else "") + "-entregue.json"
if ENSAIO: sys.exit(0)   # 09/12: o ensaio apagava o relatório verdadeiro do dia
json.dump(relatorio, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("\nrelatório:", out)
