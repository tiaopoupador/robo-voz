# O BANCO do canal no Google Drive (Tiao Poupador/banco): toda imagem e todo vídeo gerado mora aqui, com nome que diz o que é,
# e o robô procura aqui antes de gerar de novo.
# 09/12/2026 (Ed: «temos que criar isso e arranjar uma forma de nomear todos e tambem de fazer o robo procurar imagens e videos
# ali se necessario e todas imagens e videos que forem geradas devem estar nesse nosso banco!»).
#
# As pastas:  banco/capas  banco/cenas (com gente)  banco/cenarios (lugar vazio)  banco/objetos  banco/clipes (GIF e vídeo)
#             banco/poses e banco/marca-dagua ficam como estão.
# O nome:     <categoria>_<quem>_<o-que>_v<NN>-<codigo>.<ext>
#             ex.: cena_cida-tiao_cida-calcada_v07-M01-a.jpg  ·  cenario_ninguem_fachada_v07-cf.jpg  ·  capa_cida_balcao-azul_v07-CAPA.jpg
# A ficha:    banco/CATALOGO.csv, UMA só, com uma linha por arquivo (o pedido inteiro em «descricao», para a busca).
# Uso: python fabrica/banco.py NN            (depois de montar: guarda tudo o que o vídeo usou; o publicar.py chama)
#      python fabrica/banco.py procurar palavras...
import csv, datetime, importlib, io, json, os, re, sys, unicodedata
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica import drive
from fabrica.drive import D, api
PASTAS = {"capa": "capas", "cena": "cenas", "cenario": "cenarios", "objeto": "objetos", "clipe": "clipes"}
COLS = ["arquivo", "categoria", "personagens", "o_que", "descricao", "fonte", "video", "codigo", "usado_em", "data", "drive_id"]
ELENCO = ["tiao", "cida", "valeria", "marcos", "sandra", "rafa", "jessica", "lourival", "patricia"]
_cache = {}

def slug(s, n=50):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")[:n].strip("-")

def quem_de(refs):
    """['cida-ficha.jpg', 'tiao-ficha-oficial.jpg'] ou 'T+N' ou 'meta-cida-calcada' -> 'cida-tiao'"""
    txt = " ".join(refs) if isinstance(refs, (list, tuple)) else str(refs)
    gente = [p for p in ELENCO if re.search(rf"\b{p}", txt.lower())]
    return "-".join(gente) or "ninguem"

def nome(cat, quem, o_que, NN, cod, ext):
    o = re.sub(r"^(meta|cf|flow)-", "", slug(o_que))   # «meta-cida-calcada» -> «cida-calcada»
    return f"{cat}_{quem}_{o}_v{NN}-{slug(cod, 20) or 'x'}{ext.lower()}"

def raiz():
    if "b" not in _cache: _cache["b"] = drive.pasta("banco", drive.pasta("Tiao Poupador"))
    return _cache["b"]

def pasta(cat):
    k = "p-" + cat
    if k not in _cache: _cache[k] = drive.pasta(PASTAS[cat], raiz())
    return _cache[k]

def catalogo():
    if "cat" not in _cache:
        f = [x for x in drive.listar(raiz()) if x["name"] == "CATALOGO.csv"]
        txt = api(f"{D}/{f[0]['id']}?alt=media", bruto=True).decode("utf-8-sig") if f else ""
        _cache["cat"] = list(csv.DictReader(io.StringIO(txt), delimiter=";")) if txt else []
    return _cache["cat"]

def gravar_catalogo():
    buf = io.StringIO(); w = csv.DictWriter(buf, COLS, delimiter=";", extrasaction="ignore"); w.writeheader(); w.writerows(catalogo())
    arq = f"{P}/fabrica/saida/CATALOGO.csv"; os.makedirs(os.path.dirname(arq), exist_ok=True)
    open(arq, "w", encoding="utf-8-sig", newline="").write(buf.getvalue())
    velhos = [x for x in drive.listar(raiz()) if x["name"] == "CATALOGO.csv"]
    drive.subir(arq, raiz())   # sobe primeiro, apaga o velho depois (se cair no meio, a ficha antiga fica)
    for x in velhos: api(f"{D}/{x['id']}", metodo="DELETE", bruto=True)

def tem(nm): return any(l["arquivo"].endswith("/" + nm) for l in catalogo())

def guardar(cat, quem, o_que, NN, cod, ext, descricao="", fonte="", local=None, drive_id=None, mover=False):
    """põe um arquivo no banco (do PC: `local`; já no Drive: `drive_id`, copiado ou movido) e escreve a linha da ficha.
    Não grava a ficha no Drive: quem chama faz gravar_catalogo() no fim (uma vez só)."""
    nm = nome(cat, quem, o_que, NN, cod, ext)
    if tem(nm): return nm, False
    if local: novo = drive.subir(local if os.path.basename(local) == nm else _renomeado(local, nm), pasta(cat))["id"]
    elif mover:
        f = api(f"{D}/{drive_id}?fields=parents")
        api(f"{D}/{drive_id}?addParents={pasta(cat)}&removeParents={','.join(f.get('parents', []))}", {"name": nm}, "PATCH"); novo = drive_id
    else: novo = api(f"{D}/{drive_id}/copy", {"name": nm, "parents": [pasta(cat)]})["id"]
    catalogo().append({"arquivo": f"{PASTAS[cat]}/{nm}", "categoria": cat, "personagens": quem, "o_que": slug(o_que),
                       "descricao": re.sub(r"\s+", " ", descricao)[:600], "fonte": fonte, "video": NN, "codigo": cod,
                       "usado_em": NN, "data": datetime.date.today().isoformat(), "drive_id": novo})
    return nm, True

def _renomeado(local, nm):
    import shutil, tempfile
    d = f"{tempfile.mkdtemp()}/{nm}"; shutil.copy(local, d); return d

def _comuns():
    """palavras que estão em mais de 15% das fichas (estilo, «cartoon», «light»...): não dizem o que a imagem mostra"""
    if "comuns" not in _cache:
        from collections import Counter
        c = Counter(w for l in catalogo() for w in {x for x in slug(l["descricao"], 1200).split("-") if len(x) > 3})
        _cache["comuns"] = {w for w, n in c.items() if n > 0.15 * max(1, len(catalogo()))}
    return _cache["comuns"]

def procurar(texto, categorias=("cenario", "objeto"), evitar=(), minimo=0.7):
    """a melhor linha da ficha para este pedido, ou None. Só reaproveita lugar vazio e objeto (cena com gente é sempre nova:
    cada vídeo conta a sua história) e nunca o que saiu nos vídeos de `evitar` (os últimos, para não repetir imagem)."""
    comuns = _comuns()
    pal = {w for w in slug(texto, 1200).split("-") if len(w) > 3} - comuns
    if not pal: return None
    melhor, nota = None, 0.0
    for l in catalogo():
        if l["categoria"] not in categorias or set(l.get("usado_em", "").split()) & set(evitar): continue
        oq = {w for w in slug(l["o_que"], 200).split("-") if len(w) > 3}
        ds = {w for w in slug(l["descricao"], 1200).split("-") if len(w) > 3} - comuns
        n1 = len(oq & pal) / len(oq) if oq else 0                # o nome do arquivo bate com o pedido?
        n2 = len(pal & ds) / len(pal) if ds else n1               # e a descrição (o pedido antigo) parece com o novo?
        n = (n1 + n2) / 2
        if n > nota: melhor, nota = l, n
    return melhor if nota >= minimo else None

def usado(linha, NN):
    us = linha.get("usado_em", "").split()
    if NN not in us: linha["usado_em"] = " ".join(us + [NN])

# ---- o que um vídeo gerou: descrição de cada código a partir do cenas.py ----
def fichas_do_video(NN):
    """código -> (chave, pedido em inglês, quem). Lê o cenas.py e a lista de códigos do pedidos.py."""
    C = importlib.import_module(f"fabrica.videos.v{NN}.cenas")
    out = {}
    cj = f"{P}/fabrica/saida/{NN}-codigos.json"
    cod = json.load(open(cj)) if os.path.exists(cj) else {}
    ped = getattr(C, "PEDIDO", {}); img = getattr(C, "IMG", {})
    for chave, c in cod.items():
        refs = img.get(chave, ("", ""))[1] if isinstance(img.get(chave, ("", ""))[1], str) else ""
        out[c] = (chave, ped.get(chave, ""), quem_de([refs, chave, ped.get(chave, "")[:250]]))
    for chave, v in img.items():
        if v[0] == "cf": out["cf-" + chave] = (chave, v[2] if len(v) > 2 else "", quem_de([v[1] if isinstance(v[1], str) else "", chave]))
    capas = ([getattr(C, "CAPA", None)] + list(getattr(C, "CAPAS_TESTE", [])))[:3]  # Ed, 10/12: so 3 capas
    for j, cp in enumerate(c for c in capas if c):
        cc = "CAPA" if j == 0 else f"CAPA-{'ABCDE'[j]}"
        out[cc] = (cp[2] if len(cp) > 2 else "capa", cp[1], quem_de([cp[0], cp[1][:250]]))
    return out

def categoria_de(cod, ext, quem, chave=""):
    if ext.lower() in (".gif", ".mp4", ".mov", ".webm"): return "clipe"
    if cod.upper().startswith("CAPA"): return "capa"
    if quem == "ninguem": return "objeto" if re.search(r"objeto|close|detalhe|nota|cartao|celular|moeda", chave) else "cenario"
    return "cena"

def guardar_no_banco(NN):
    """depois de montar: tudo o que o vídeo usou (entrada do Drive + imagens do robô) entra no banco, sem repetir"""
    fx = fichas_do_video(NN); r = drive.achar("Tiao Poupador"); novos = 0; total = 0
    e = drive.achar(f"video-{NN}", drive.achar("entrada", r))
    for f in (drive.listar(e) if e else []):
        if f["mimeType"].endswith("folder"): continue
        n, ext = os.path.splitext(f["name"]); cod = n.split("_")[0]
        chave, ped, quem = fx.get(cod, fx.get(cod.split("-")[0].upper(), (n, "", quem_de(n))))
        cat = categoria_de(cod, ext, quem, chave)
        fonte = "manus" if f["name"] in _manus(NN) else "meta.ai/Flow (Ed)"
        _, novo = guardar(cat, quem, chave, NN, cod, ext, ped, fonte, drive_id=f["id"]); novos += novo; total += 1
    v = drive.achar(f"video-{NN}", drive.achar("robo", r)); img = drive.achar("img", v) if v else None
    for f in (drive.listar(img) if img else []):
        k, ext = os.path.splitext(f["name"]); chave, ped, quem = fx.get("cf-" + k, (k, "", quem_de(k)))
        _, novo = guardar(categoria_de("cf", ext, quem, chave), quem, chave, NN, "cf", ext, ped, "cloudflare", drive_id=f["id"]); novos += novo; total += 1
    gravar_catalogo(); print(f"banco: {novos} arquivos novos, {total} do vídeo {NN}")
    return novos, total

def _manus(NN):
    g = f"{P}/fabrica/saida/manus-gastos.csv"
    if not os.path.exists(g): return set()
    return {n for l in open(g, encoding="utf-8") if l.startswith(NN + ",") and len(l.split(",")) > 4 for n in l.strip().split(",")[4].split()}

if __name__ == "__main__":
    if sys.argv[1] == "procurar": print(procurar(" ".join(sys.argv[2:]), categorias=tuple(PASTAS)))
    else: guardar_no_banco(sys.argv[1])
