# 09/12/2026 (Ed: «todos os dias a manus ela nos da creditos onde podemos criar imagens»): a porta para a Manus pela API.
# Só créditos grátis (300 por dia + bônus): o robô vê o saldo antes e para quando não chega. Nada aqui compra crédito.
# Uso de teste: python fabrica/manus.py saldo | python fabrica/manus.py imagem "prompt" saida.png [ref1.jpg ...]
import base64, json, re, mimetypes, os, sys, time, urllib.request
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/..")
API = "https://api.manus.ai/v2/"

class LimiteDoDia(Exception):
    """o plano grátis da Manus já fez as 10 imagens do dia"""

def chave():
    if os.environ.get("MANUS_TIAO"): return os.environ["MANUS_TIAO"]
    for l in open(f"{P}/acessos.env", encoding="utf-8"):
        if l.startswith("MANUS_TIAO="): return l.split("=", 1)[1].strip()
    raise SystemExit("falta a chave MANUS_TIAO")

def chamar(ep, corpo=None, q=""):
    r = urllib.request.Request(API + ep + q, data=json.dumps(corpo).encode() if corpo is not None else None,
                               headers={"x-manus-api-key": chave(), "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if not d.get("ok"): raise RuntimeError(f"Manus {ep}: {d.get('error')}")
    return d

def saldo():
    return chamar("usage.availableCredits")["total_credits"]

LIMITE_DIA = 10   # imagens grátis por dia (medido a 09/12; o dia vira às 00:00 UTC = 21h de Brasília)

def imagens_hoje():
    """quantas imagens já saíram hoje (dia UTC da Manus), pelo histórico de créditos: uma imagem gasta uns 12 a 14,
    um pedido de 2 imagens uns 24; tentativa recusada pelo limite gasta 2 a 4 e não conta"""
    import datetime as _dt
    ini = _dt.datetime.now(_dt.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    n = 0
    for x in chamar("usage.list", q="?limit=100").get("data", []):
        c = -int(x.get("credits", 0))
        if float(x.get("created_at", 0)) >= ini and x.get("type", "cost") == "cost" and c >= 10: n += max(1, round(c / 12))
    return n

def _parte(arq):
    mime = mimetypes.guess_type(arq)[0] or "image/jpeg"
    return {"type": "file", "filename": os.path.basename(arq), "mime_type": mime,
            "file_data": f"data:{mime};base64," + base64.b64encode(open(arq, "rb").read()).decode()}

def mensagens(tid):
    # o FinMoovi já mediu (manus-client.js): a lista vem em "messages" e a imagem em assistant_message.attachments[].url
    return chamar("task.listMessages", q=f"?task_id={tid}&order=asc&limit=200").get("messages", [])

def estado(tid):
    return str(chamar("task.detail", q=f"?task_id={tid}").get("task", {}).get("status", ""))

def anexos(msgs):
    return [a for m in msgs for a in ((m.get("assistant_message") or {}).get("attachments") or [])]

def imagem(prompt, saida, refs=(), modelo="Nano Banana 2.1", espera=900, quantas=1):
    """Pede `quantas` imagens (1 ou 2) numa tarefa só e grava em `saida` (ou saida-1, saida-2...). Devolve (arquivos, créditos)."""
    antes = saldo()
    texto = (f"Use {modelo}. Generate exactly {quantas} separate image file{'s' if quantas > 1 else ''} and return only the image file{'s' if quantas > 1 else ''}. "
             "Do not ask questions, do not make a GIF or a video, no text answer.\n"
             + ("The attached images are our OFFICIAL CHARACTER SHEETS. Every character must be IDENTICAL to them: same face, age, "
                "body, hair, mustache, skin, clothes and drawing style. Use them only as reference, never copy the sheet layout.\n" if refs else "")
             + f"Prompt:\n{prompt}")
    t = chamar("task.create", {"message": {"content": [{"type": "text", "text": texto}] + [_parte(r) for r in refs]},
                               "interactive_mode": False, "locale": "pt-BR", "hide_in_task_list": False, "title": "Tiao: " + os.path.basename(saida)})
    tid = t.get("task_id") or t.get("data", {}).get("task_id") or t.get("id")
    return baixar(tid, saida, antes, espera, quantas)

def baixar(tid, saida, antes=None, espera=900, quantas=1):
    fim, st = time.time() + espera, ""
    while time.time() < fim:
        st = estado(tid)
        # 09/12 (medido): no meio da imagem a Manus fica «waiting» à espera da própria geração, e depois volta a correr.
        # Só se para no «waiting» quando ela faz uma pergunta (num robô ninguém responde).
        if st == "waiting":
            ult = [m for m in mensagens(tid) if m.get("type") == "status_update"][-1:]
            tipo = ((ult[0]["status_update"].get("status_detail") or {}).get("waiting_for_event_type", "")) if ult else ""
            if "AskUser" not in tipo: time.sleep(15); continue
        if st in ("stopped", "error", "waiting"): break
        time.sleep(15)
    msgs = mensagens(tid)
    open(saida + ".log.json", "w", encoding="utf-8").write(json.dumps(msgs, ensure_ascii=False, indent=1))
    imgs = [a for a in anexos(msgs) if str(a.get("content_type", "")).startswith("image/") or re.search(r"\.(png|jpe?g|webp)$", a.get("filename", ""), re.I)]
    if not imgs:
        # 09/12 (medido): além dos créditos, o plano grátis tem um LIMITE DE 10 IMAGENS POR DIA, que volta às 00:00 UTC
        # (21h de Brasília). Passado o limite, cada tentativa ainda gasta uns 3 créditos e não sai nada: para-se o dia.
        txt = " ".join(str((m.get("assistant_message") or {}).get("content", "")) for m in msgs)
        if re.search(r"limite di[aá]rio|daily limit", txt, re.I): raise LimiteDoDia(txt[-200:])
        raise RuntimeError(f"a Manus não devolveu imagem (tarefa {tid}, estado {st})")
    if len(imgs) < quantas: raise RuntimeError(f"a Manus devolveu {len(imgs)} de {quantas} imagens (tarefa {tid})")
    base, ext = os.path.splitext(saida); feitos = []
    for k, a in enumerate(imgs[-quantas:]):
        dst = saida if quantas == 1 else f"{base}-{k + 1}{ext}"
        urllib.request.urlretrieve(a["url"], dst); feitos.append(dst)
    return feitos, (antes - saldo()) if antes is not None else None

if __name__ == "__main__":
    if sys.argv[1] == "saldo": print(saldo())
    elif sys.argv[1] == "imagem":
        print(imagem(sys.argv[2], sys.argv[3], sys.argv[4:]))
    elif sys.argv[1] == "baixar": print(baixar(sys.argv[2], sys.argv[3]))
