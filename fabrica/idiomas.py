# Peca do robo: o video em outros idiomas (Ed, 14/11/2026: «pode ir com sua sugestao!»).
# 1) legenda em portugues (do TEXTO DO ROTEIRO, com o tempo da voz) -> fabrica/saida/NN-legenda-pt-BR.srt  (gratis)
# 2) traducao da legenda, do titulo e da descricao para espanhol e ingles (Claude, PAGO: dizer o custo antes) -> NN-legenda-es.srt, NN-legenda-en.srt, NN-idiomas.json
# 3) sobe tudo no YouTube: as 3 legendas e o titulo/descricao em cada idioma (gratis)
# Uso: python fabrica/idiomas.py 02 legenda | traduzir | subir
import json, os, re, sys, uuid
P = os.path.dirname(os.path.abspath(__file__)) + "/.."; sys.path.insert(0, P)
from fabrica.sincronia import alinhar
NN, ACAO = sys.argv[1], sys.argv[2]
SAI = f"{P}/fabrica/saida"; IDIOMAS = {"es": "espanhol (América Latina)", "en": "inglês (Estados Unidos)"}
MODELO = "claude-sonnet-5-5"  # o mesmo do posts.py; US$ 2 / US$ 10 por milhao de tokens
# 28/11 (Ed: «se falhar use o haiku»): --pago --haiku usa o Haiku 5.5 (US$ 1 / US$ 5), mais barato
if "--haiku" in sys.argv: MODELO = "claude-haiku-5-5"
# 14/11: no 02 custou US$ 0,47 (o "pensar" do modelo dobrou a saida); effort "low" para traduzir. Esperado: uns US$ 0,25 por video.

def blocos():
    """frases curtas (ate ~12 palavras ou 6 s) com o tempo da fala; o texto e o do roteiro (numeros ja em algarismos)"""
    out, cur = [], []
    ALIN = [list(o) for o in alinhar(NN)]
    # 19/11: com a vinheta no meio da voz, tudo o que vem depois anda 4,5 s (igual ao montar.py), senao a legenda chega antes
    import importlib; VIN = getattr(importlib.import_module(f"fabrica.videos.v{NN}.cenas"), "VINHETA", None)
    if VIN is not None:
        VT = round(max(o[1] for o in ALIN if o[3] == VIN) + 0.25, 2)
        for o in ALIN:
            if o[0] >= VT: o[0] = round(o[0] + 4.5, 3); o[1] = round(o[1] + 4.5, 3)
    for o in ALIN:
        o = list(o); o[2] = re.sub(r"Fin\s*M[óúuo]+vi", "FinMoovi", o[2], flags=re.I).replace("*", "")
        if cur and (o[3] != cur[-1][3]): out.append(cur); cur = []
        cur.append(o)
        if re.search(r"[.!?]\W*$", o[2]) or len(cur) >= 12 or cur[-1][1] - cur[0][0] > 6: out.append(cur); cur = []
    if cur: out.append(cur)
    return [(b[0][0], b[-1][1], _sigla(" ".join(w[2] for w in b))) for b in out]
# 01/12/2026: a sigla soletrada para a voz volta a ser sigla na legenda («cê pê éfe» -> CPF)
def _sigla(t):
    for fala, s in (("cê pê éfe", "CPF"), ("ésse u vê", "SUV"), ("í ene ésse ésse", "INSS")): t = re.sub(fala, s, t, flags=re.I)
    return t

def hms(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
def srt(cues, textos): return "\n".join(f"{i + 1}\n{hms(a)} --> {hms(b)}\n{t}\n" for i, ((a, b, _), t) in enumerate(zip(cues, textos)))

def youtube_md():
    md = open(f"{P}/capas/video-{NN}/YOUTUBE.md", encoding="utf-8").read()
    return (re.search(r"## Título[^\n]*\n(.+)", md).group(1).strip(), re.search(r"## Descrição\n```\n(.*?)\n```", md, re.S).group(1).strip())

cues = blocos()
if ACAO == "legenda":
    open(f"{SAI}/{NN}-legenda-pt-BR.srt", "w", encoding="utf-8").write(srt(cues, [c[2] for c in cues]))
    print(len(cues), "legendas;", sum(len(c[2].split()) for c in cues), "palavras")

elif ACAO == "traduzir":
    import anthropic, urllib.request
    from fabrica.google import chaves
    cli = anthropic.Anthropic(api_key=chaves()["CLAUDE_TIAO"]); titulo, desc = youtube_md(); res, custo = {}, 0.0
    GRATIS = "@cf/meta/llama-4-scout-17b-16e-instruct"  # Cloudflare Workers AI, na conta gratis do Tiao
    class _R:  # imita o r.usage do Claude, para o resto do codigo nao mudar
        class usage: input_tokens = 0; output_tokens = 0
    def gratis(msg):
        e = chaves()
        # o modelo gratis erra JSON com quebras de linha: pede-se um formato de texto simples, com marcadores
        so_linhas = "'linhas' vazio" not in msg and "Devolva 'linhas' vazio" not in msg
        msg = msg.replace("Devolva 'linhas' vazio.", "").replace("Devolva 'titulo' e 'descricao' vazios. ", "")
        fmt = ("\n\nResponda SÓ assim, sem mais nada:\nLINHAS:\n1. <tradução da linha 1>\n2. <tradução da linha 2>\n(...)" if so_linhas else
               "\n\nResponda SÓ assim, sem mais nada:\nTITULO: <o título traduzido>\nDESCRICAO:\n<a descrição traduzida, com as mesmas quebras de linha>\nFIM")
        for tentativa in (1, 2, 3):
            req = urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{e['CLOUDFLARE_TIAO_CONTA']}/ai/run/{GRATIS}",
                                         data=json.dumps({"messages": [{"role": "user", "content": msg + fmt}], "max_tokens": 8000,
                                                          "temperature": 0.2}).encode(),
                                         headers={"Authorization": "Bearer " + e["CLOUDFLARE_TIAO"], "Content-Type": "application/json"})
            try: r = json.loads(urllib.request.urlopen(req, timeout=300).read())["result"]["response"]
            except Exception as ex: print(f"gratis: a Cloudflare nao respondeu (tentativa {tentativa}): {ex}"); continue
            if so_linhas:
                # cada linha volta com o MESMO numero da entrada; falta um numero = pede de novo (o gratis juntava linhas e a
                # legenda andava: no 06 a linha 100 em espanhol era a frase seguinte)
                n = len(re.findall(r"(?m)^\d+\. ", msg.split("LINHAS:", 1)[-1]))
                por = {}
                for l in r.split("LINHAS:", 1)[-1].splitlines():
                    m = re.match(r"^\s*(\d+)[.)]\s*(.+)", l)
                    if m and 1 <= int(m.group(1)) <= n and int(m.group(1)) not in por: por[int(m.group(1))] = m.group(2).strip()
                if len(por) == n: return _R, {"titulo": "", "descricao": "", "linhas": [por[i] for i in range(1, n + 1)]}
            else:
                t = re.search(r"TITULO:\s*(.+)", r); d = re.search(r"(?:DESCRI[CÇ][AÃ]O|DESCRIPCI[OÓ]N|DESCRIPTION):\s*\n(.*?)(?:\n(?:FIM|FIN|END)\b|$)", r, re.S)  # 02/12: o gratis traduz o marcador
                orig_t = re.search(r"TÍTULO:\n(.+)", msg)
                if t and d and (not orig_t or len(t.group(1).strip()) >= 0.6 * len(orig_t.group(1))):  # titulo cortado = de novo
                    return _R, {"titulo": t.group(1).strip(), "descricao": d.group(1).strip(), "linhas": []}
            print(f"gratis: resposta fora do formato (tentativa {tentativa}): {r[:120]!r}")
        raise SystemExit("a traducao gratis falhou 3 vezes; a paga (--pago) so com o «pode» do Ed")
    ESQ = {"type": "object", "additionalProperties": False, "required": ["titulo", "descricao", "linhas"],
           "properties": {"titulo": {"type": "string"}, "descricao": {"type": "string"}, "linhas": {"type": "array", "items": {"type": "string"}}}}
    for lg, nome in IDIOMAS.items():
        # 19/11 (o en voltou com 342 de 343 linhas e o es ja pago se perdeu): cada idioma fica guardado assim que sai;
        # quem ja tem a legenda pronta so traduz titulo e descricao (centavos); faltou linha = tenta de novo uma vez.
        cache = f"{SAI}/{NN}-idiomas-{lg}.json"
        if os.path.exists(cache): res[lg] = json.load(open(cache, encoding="utf-8")); print(f"{lg}: ja estava pronto"); continue
        so_texto = os.path.exists(f"{SAI}/{NN}-legenda-{lg}.srt") and "--refazer" not in sys.argv
        BASE = (f"Traduza para {nome} {{pede}} de um vídeo do YouTube do canal brasileiro 'Tião Poupador' "
                "(desenho animado sobre dinheiro do dia a dia). Tom natural e falado, frases curtas como numa legenda. Mantenha: os nomes das pessoas "
                "(Tião, Sandra, Marcos, Valéria, Cida), 'FinMoovi', os valores em R$ como estão, os links, as hashtags e as quebras de linha da descrição. "
                "O título até 100 caracteres, com o mesmo mistério do original. Nunca use travessão. ")
        def pedir(msg):
            global custo
            # 28/11 (Ed: «como o FinMoovi faz? me parece que ele nao gasta tanto assim!»; «Traducao pode ser»): primeiro o modelo
            # GRATIS da Cloudflare do Tiao (como o FinMoovi faz com os gratuitos); o Claude pago so com --pago (e com o «pode»).
            if "--pago" not in sys.argv: return gratis(msg)
            with cli.messages.stream(model=MODELO, max_tokens=64000, output_config={"effort": "low", "format": {"type": "json_schema", "schema": ESQ}},
                                     messages=[{"role": "user", "content": msg}]) as s:
                r = s.get_final_message()
            custo += (r.usage.input_tokens * 0.1e-6 + r.usage.output_tokens * 0.5e-6) if "haiku" in MODELO else (r.usage.input_tokens * 2e-6 + r.usage.output_tokens * 10e-6)
            return r, json.loads(next(b.text for b in r.content if b.type == "text"))
        # 1) titulo e descricao (centavos)
        PARC = f"{SAI}/{NN}-idiomas-{lg}-parcial.json"  # 28/11: o PC mata o programa por falta de memoria; guarda pedaco a pedaco
        r, d = pedir(BASE.replace("{pede}", "o título e a descrição") + "Devolva 'linhas' vazio.\n\n" + f"TÍTULO:\n{titulo}\n\nDESCRIÇÃO:\n{desc}")
        d["linhas"] = []
        # 2) as legendas em pedacos de 60 (23/11/2026: no 04 o en voltou 2x com 279 de 280, inteiro, e perderam-se os dois
        #    pagamentos; com pedacos pequenos ele nao junta linhas, e so o pedaco que falhar e pedido de novo)
        if not so_texto:
            PED = 60 if "--pago" in sys.argv else 15  # o gratis acerta melhor com pedacos pequenos
            for ini in range(0, len(cues), PED):
                bloco = cues[ini:ini + PED]
                _pc = json.load(open(PARC, encoding="utf-8")) if os.path.exists(PARC) else []
                if len(_pc) >= ini + len(bloco): d["linhas"] = _pc[:ini + len(bloco)]; continue
                for tentativa in (1, 2, 3):
                    numeradas = "\n".join(f"{i + 1}. {c[2]}" for i, c in enumerate(bloco))
                    _, dd = pedir(BASE.replace("{pede}", f"as {len(bloco)} linhas de legenda") + "Devolva 'titulo' e 'descricao' vazios. "
                                  f"Devolva exatamente {len(bloco)} linhas, na mesma ordem, sem os números. Uma linha de entrada = uma linha de saída, nunca junte duas.\n\nLINHAS:\n{numeradas}")
                    if len(dd["linhas"]) == len(bloco): d["linhas"] += dd["linhas"]; json.dump(d["linhas"], open(PARC, "w", encoding="utf-8"), ensure_ascii=False); break
                    print(f"{lg}: pedaco {ini + 1}: voltaram {len(dd['linhas'])} de {len(bloco)} (tentativa {tentativa}, custo ate agora US$ {custo:.3f})")
                    if tentativa == 3:
                        import datetime; open(f"{P}/gastos-claude.csv", "a", encoding="utf-8").write(f"{datetime.date.today()},video {NN} traducao {lg} falhou (Sonnet),{custo:.3f}\n")
                        raise SystemExit(f"{lg}: o pedaco {ini + 1} falhou 3 vezes, nada subiu")
        d["linhas"] = [re.sub(r"\s*[\u2013\u2014]\s*", ", ", l) for l in d["linhas"]]  # sem travessao, nunca
        res[lg] = d; json.dump(d, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if d["linhas"]: open(f"{SAI}/{NN}-legenda-{lg}.srt", "w", encoding="utf-8").write(srt(cues, d["linhas"]))
        print(f"{lg}: ok ({r.usage.input_tokens} entrada, {r.usage.output_tokens} saida) custo ate agora US$ {custo:.3f}")
    json.dump(res, open(f"{SAI}/{NN}-idiomas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"custo total: US$ {custo:.3f}")
    import datetime; open(f"{P}/gastos-claude.csv", "a", encoding="utf-8").write(f"{datetime.date.today()},video {NN} traducao es e en ({(MODELO if "--pago" in sys.argv else "gratis Cloudflare")}),{custo:.3f}\n")  # o livro dos gastos (CLAUDE.md, regras de custo)

elif ACAO == "subir":
    from fabrica.google import api
    vid = json.load(open(f"{P}/capas/video-{NN}/publicado.json", encoding="utf-8"))["id"]
    # 20/11: sobe o que ja estiver pronto (a legenda pt-BR e de graca; um idioma sem traducao fica para depois, sem travar o resto)
    ij = f"{SAI}/{NN}-idiomas.json"
    res = json.load(open(ij, encoding="utf-8")) if os.path.exists(ij) else {}
    for lg in IDIOMAS:
        c = f"{SAI}/{NN}-idiomas-{lg}.json"
        if lg not in res and os.path.exists(c): res[lg] = json.load(open(c, encoding="utf-8"))
    res = {lg: d for lg, d in res.items() if d.get("titulo")}
    v = api(f"https://www.googleapis.com/youtube/v3/videos?part=snippet,localizations&id={vid}")["items"][0]
    sn = v["snippet"]; sn["defaultLanguage"] = "pt-BR"; sn["defaultAudioLanguage"] = "pt-BR"
    loc = v.get("localizations", {}); loc.update({lg: {"title": d["titulo"][:100], "description": d["descricao"][:5000]} for lg, d in res.items()})
    api("https://www.googleapis.com/youtube/v3/videos?part=snippet,localizations", {"id": vid, "snippet": {k: sn[k] for k in ("title", "description", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in sn}, "localizations": loc}, "PUT")
    print("titulo e descricao em", ", ".join(res))
    ja = {c["snippet"]["language"] for c in api(f"https://www.googleapis.com/youtube/v3/captions?part=snippet&videoId={vid}").get("items", [])}
    for lg, nome in [("pt-BR", "Português"), ("es", "Español"), ("en", "English")]:
        if lg in ja: print(lg, "ja tinha"); continue
        if not os.path.exists(f"{SAI}/{NN}-legenda-{lg}.srt"): print(lg, "sem legenda pronta: fica para depois"); continue
        meta = json.dumps({"snippet": {"videoId": vid, "language": lg, "name": nome, "isDraft": False}}).encode()
        corpo = open(f"{SAI}/{NN}-legenda-{lg}.srt", "rb").read(); b = uuid.uuid4().hex
        dados = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n".encode() + meta +
                 f"\r\n--{b}\r\nContent-Type: application/x-subrip\r\n\r\n".encode() + corpo + f"\r\n--{b}--".encode())
        api("https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", dados, "POST", f"multipart/related; boundary={b}")
        print("legenda", lg, "no ar")
