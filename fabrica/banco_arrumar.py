# 09/12/2026 (Ed: «temos que criar isso e arranjar uma forma de nomear todos»): arruma UMA vez o banco que já existia.
#   1. banco/imagens e banco/clipes (nomes como «v07_M15-a.jpg», que não diziam nada): cada arquivo ganha o nome novo
#      (<categoria>_<quem>_<o-que>_v<NN>-<codigo>) e muda para a pasta da categoria. Só se renomeia e move DENTRO do Drive:
#      nada se apaga, nada se baixa.
#   2. o que os vídeos usaram e ainda não estava no banco (entrada/video-NN e as imagens do robô) é copiado para lá.
#   3. o banco do PC (pasta banco/, com o CATALOGO.csv antigo) sobe para o Drive, com a categoria e a descrição que já tinha.
#      A pasta do PC NÃO se apaga aqui (a montagem na nuvem ainda lê dela pelo cofre): isso só com o «pode» do Ed.
# Uso: python fabrica/banco_arrumar.py [--ensaio]
import csv, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica import banco, drive
ENSAIO = "--ensaio" in sys.argv
VIDEOS = [f"{n:02d}" for n in range(1, 10)]
fichas = {}
for NN in VIDEOS:
    if not os.path.exists(f"{P}/fabrica/videos/v{NN}/cenas.py"): continue
    subprocess.run([sys.executable, f"{P}/fabrica/pedidos.py", NN], capture_output=True, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    try: fichas[NN] = banco.fichas_do_video(NN)
    except Exception as e: print(f"   (vídeo {NN}: sem a ficha das cenas: {e})"); fichas[NN] = {}

# 1. o que já está no banco do Drive
n1 = 0
for velha in ("imagens", "clipes"):
    pid = drive.achar(velha, banco.raiz())
    for f in (drive.listar(pid) if pid else []):
        m = re.match(r"v(\d\d)_([^_.]+)(?:_(.*))?(\.\w+)$", f["name"])
        if not m: print("   ? sem padrão, fica:", f["name"]); continue
        NN, cod, desc, ext = m[1], m[2], m[3] or "", m[4]
        if cod.lower().startswith("capa"): cod = "CAPA" + cod[4:].upper()
        fx = fichas.get(NN, {})
        if cod == "cf": chave, ped, quem = fx.get("cf-" + desc, (desc, "", banco.quem_de(desc)))
        else:
            chave, ped, quem = fx.get(cod, fx.get(cod.split("-")[0].upper(), (desc or cod, "", banco.quem_de(desc))))
            if quem == "ninguem" and desc: quem = banco.quem_de(desc)
        cat = banco.categoria_de(cod, ext, quem, chave + " " + desc)
        o_que = chave if chave not in (cod,) else desc or cod
        fonte = "cloudflare" if cod == "cf" else "meta.ai/Flow (Ed)"
        if ENSAIO:
            if n1 < 25: print(f"   {f['name']}  ->  {banco.PASTAS[cat]}/{banco.nome(cat, quem, o_que, NN, cod, ext)}")
        else: banco.guardar(cat, quem, o_que, NN, cod, ext, ped, fonte, drive_id=f["id"], mover=True)
        n1 += 1
print(f"1. banco do Drive: {n1} arquivos com nome novo")
if not ENSAIO: banco.gravar_catalogo()

# 2. o que os vídeos usaram e faltava no banco
if not ENSAIO:
    for NN in fichas:
        try: banco.guardar_no_banco(NN)
        except Exception as e: print(f"   vídeo {NN}: {e}")

# 3. o banco do PC
n3 = 0
CAT = {"cenarios": "cenario", "objetos": "objeto", "referencia": None}
for l in csv.DictReader(open(f"{P}/banco/CATALOGO.csv", encoding="utf-8-sig"), delimiter=";"):
    arq = f"{P}/banco/{l['arquivo']}"
    if not os.path.exists(arq) or l["arquivo"].startswith("referencia/"): continue
    ext = os.path.splitext(arq)[1]; quem = banco.quem_de(l.get("personagens", "") + " " + l["arquivo"])
    cat = "clipe" if l["tipo"] == "video" or ext.lower() in (".mp4", ".gif") else CAT.get(l["arquivo"].split("/")[1], None) or ("cenario" if quem == "ninguem" else "cena")
    o_que = " ".join(x for x in (l.get("lugar", ""), l.get("acao", ""), l.get("emocao", "")) if x) or os.path.splitext(os.path.basename(arq))[0]
    NN = (re.search(r"video0?(\d+)", l["arquivo"]) or re.search(r"v(\d\d)", l["arquivo"]) or [None, "00"])[1].zfill(2)
    cod = slug_cod = banco.slug(os.path.splitext(os.path.basename(arq))[0], 20)
    if ENSAIO:
        if n3 < 10: print(f"   PC {l['arquivo']}  ->  {banco.PASTAS[cat]}/{banco.nome(cat, quem, o_que, NN, cod, ext)}")
    else: banco.guardar(cat, quem, o_que, NN, cod, ext, l.get("nota", ""), l.get("fonte", "") or "PC", local=arq)
    n3 += 1
print(f"3. banco do PC: {n3} arquivos")
if not ENSAIO: banco.gravar_catalogo(); print("ficha: banco/CATALOGO.csv com", len(banco.catalogo()), "linhas")
