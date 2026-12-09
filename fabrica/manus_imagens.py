# 09/12/2026 (Ed: «todos os dias a manus ela nos da creditos onde podemos criar imagens (...) a prioridade é criar 3 capas
# de thumbnails para cada video longo e depois ir gerando as imagens necessarias para os proximos videos» e «tem q atentar
# para enviar pra manus as nossas fichas dos personagens para mantermos cada vez mais a consistencia»).
#
# Todo dia, na nuvem (imagens.yml): pega os vídeos em produção na ordem em que vão ao ar e, de cada um, faz:
#   1. as 3 capas (CAPA, CAPA-B, CAPA-C), já com o texto;
#   2. as imagens das cenas (cada pedido = 2 imagens que se completam), até acabar o crédito grátis do dia.
# Só passa ao vídeo seguinte quando o anterior tem tudo. Cada pedido leva as FICHAS OFICIAIS dos personagens que aparecem
# (banco/referencia, as mesmas que o Ed anexava no meta.ai). O que sai vai para o Drive, na pasta onde o Ed salvava à mão
# (Tiao Poupador/entrada/video-NN), com o mesmo nome: a montagem acha sozinha. GIF e clipe do Flow não se pedem aqui:
# a montagem já usa a foto com a câmera a andar.
# Só créditos grátis: antes de cada pedido vê o saldo e para quando não chega. Uso: python fabrica/manus_imagens.py [NN ...] [--ensaio]
import json, os, re, subprocess, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, P)
from fabrica import manus
ENSAIO = "--ensaio" in sys.argv
MINIMO = 40          # créditos: abaixo disto não se começa um pedido (1 imagem mediu 12; a capa com texto deve custar mais)
CAPAS = ("CAPA", "CAPA-B", "CAPA-C")   # Ed: «3 capas»
REF = f"{P}/banco/referencia"

def ficha(nome):
    """o arquivo da ficha no banco (aceita o erro antigo «.jpg.jpg» de algum cenas.py)"""
    for n in (nome, re.sub(r"(\.jpe?g|\.png)\1$", r"\1", nome)):
        if os.path.exists(f"{REF}/{n}"): return f"{REF}/{n}"
    print(f"   ⚠️ ficha não achada no banco: {nome}"); return None

def limpar(prompt):
    """tira do pedido do meta.ai o que é de GIF (a Manus faz só as imagens)"""
    prompt = prompt.split("\nThen, with these 2 images")[0]
    return "\n".join(l for l in prompt.split("\n") if not l.startswith("Gere ")).strip()

def ordem(nns):
    try:
        from fabrica.agenda import ler
        quando = {c["nn"]: c["quando"] for c in ler()["calendario"]}
    except Exception: quando = {}
    return sorted(nns, key=lambda n: quando.get(n, "9999"))

def pasta_do_video(NN):
    from fabrica import drive
    return drive.pasta(f"video-{NN}", drive.pasta("entrada", drive.pasta("Tiao Poupador")))

def fazer(NN):
    """devolve True se o vídeo ficou com tudo; False se parou (crédito acabou ou erro)"""
    from fabrica import drive
    if not os.path.exists(f"{P}/fabrica/videos/v{NN}/cenas.py"): print(f"== {NN}: ainda sem cenas.py (roteiro por escrever)"); return False
    r = subprocess.run([sys.executable, f"{P}/fabrica/pedidos.py", NN], capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    if r.returncode: print(f"== {NN}: pedidos.py falhou: {r.stderr[-400:]}"); return False
    pedidos = json.load(open(f"{P}/fabrica/saida/{NN}-manus.json", encoding="utf-8"))
    pedidos = [p for p in pedidos if not p["codigo"].startswith("CAPA") or p["codigo"] in CAPAS]   # capas primeiro (já vêm primeiro)
    pid = pasta_do_video(NN); ja = {f["name"] for f in drive.listar(pid)}
    falta = []
    for p in pedidos:
        alvos = [n for n in p["nomes"] if n.lower().endswith((".jpg", ".jpeg", ".png"))]
        cod = p["codigo"]
        tem = [n for n in alvos if n in ja or any(j.startswith(n.rsplit(".", 1)[0]) for j in ja)]
        # o Ed pode ter salvo à mão com outro nome: vale o código do começo (CAPA_..., M02-a...)
        if cod.startswith("CAPA") and any(re.match(rf"{re.escape(cod)}[_.]", j) for j in ja): continue
        if alvos and len(tem) < len(alvos): falta.append((p, alvos))
    print(f"== {NN}: {len(pedidos)} pedidos, faltam {len(falta)}")
    ok = True
    from fabrica import banco
    fx = banco.fichas_do_video(NN)
    evitar = [f"{int(NN) - k:02d}" for k in range(1, 4)]   # o que os 3 vídeos anteriores usaram não se repete
    mudou = False
    for p, alvos in falta:
        chave, ped, quem = fx.get(p["codigo"], (p["titulo"], p["prompt"], banco.quem_de(p["refs"])))
        # 09/12 (Ed: «fazer o robo procurar imagens e videos ali se necessario»): lugar vazio e objeto procuram-se primeiro no banco
        if not p["codigo"].startswith("CAPA") and quem == "ninguem" and not ENSAIO:
            achados = []
            for nm in alvos:
                l = banco.procurar(f"{chave} {ped}", evitar=evitar, minimo=0.6)
                if l and l not in achados:
                    from fabrica.drive import D, api
                    api(f"{D}/{l['drive_id']}/copy", {"name": nm, "parents": [pid]}); banco.usado(l, NN); achados.append(l); mudou = True
                    print(f"   ♻️  {nm} veio do banco: {l['arquivo']} (zero créditos)")
            alvos = alvos[len(achados):]
            if not alvos: continue
        # 09/12 (Ed: «nao poderia ser mais cedo»): o robô roda de 2 em 2 horas o dia todo; antes de pedir, conta as imagens de hoje
        # e não gasta crédito para ouvir «limite atingido»
        if not ENSAIO and manus.imagens_hoje() + len(alvos) > manus.LIMITE_DIA:
            print(f"   🕘 hoje já saíram {manus.imagens_hoje()} imagens (limite grátis {manus.LIMITE_DIA}): continua às 21h de Brasília")
            if mudou: banco.gravar_catalogo()
            return False
        s = manus.saldo()
        if s < MINIMO: print(f"   💳 saldo {s}: acabou o crédito grátis de hoje, continua amanhã"); return False
        refs = [f for f in (ficha(n) for n in p["refs"]) if f]
        print(f"   {p['codigo']} · {p['titulo']} · fichas: {', '.join(os.path.basename(f) for f in refs) or 'nenhuma'} · saldo {s}")
        if ENSAIO: continue
        tmp = tempfile.mkdtemp()
        try:
            feitos, gasto = manus.imagem(limpar(p["prompt"]), f"{tmp}/img.png", refs, quantas=len(alvos))
        except manus.LimiteDoDia:
            print("   🕘 limite grátis de 10 imagens por dia atingido: continua depois das 21h de Brasília (00:00 UTC)")
            if mudou: banco.gravar_catalogo()
            return False
        except Exception as e:
            print(f"   ❌ {e}"); ok = False; continue
        from PIL import Image
        for src, nome in zip(feitos, alvos):
            dst = f"{tmp}/{nome}"; Image.open(src).convert("RGB").save(dst, quality=92); drive.subir(dst, pid)
            # 09/12 (Ed: «todas imagens e videos que forem geradas devem estar nesse nosso banco!»): já entra no banco, com nome que diz o que é
            cod = os.path.splitext(nome)[0].split("_")[0]
            banco.guardar(banco.categoria_de(cod, ".jpg", quem, chave), quem, chave, NN, cod, ".jpg", ped, "manus", local=dst); mudou = True
        print(f"   ✅ {', '.join(alvos)} ({gasto} créditos)")
        with open(f"{P}/fabrica/saida/manus-gastos.csv", "a", encoding="utf-8") as g: g.write(f"{NN},{p['codigo']},{len(alvos)},{gasto},{' '.join(alvos)}\n")
    if mudou: banco.gravar_catalogo()
    return ok and not ENSAIO

if __name__ == "__main__":
    nns = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not nns:
        from fabrica.agenda import ler
        nns = ler().get("em_producao", [])
    print("saldo da Manus:", manus.saldo())
    for NN in ordem(nns):
        if not fazer(NN): break   # um vídeo de cada vez: só segue para o próximo quando este tem tudo
    print("saldo no fim:", manus.saldo())
