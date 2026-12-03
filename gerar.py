# Gera UMA fala do roteiro com a voz clonada. Uso: python gerar.py ref.wav <numero_da_parte> saida.wav [roteiro.txt]
#
# 09/11/2026 (Ed: «no 3:20 ele muda o idioma (...) a voz fica mais rapida», «ficou um zumbi fazendo barulho de zumbido de
# filme de terror», «fica picotando, o som some e volta»). O que estava errado e como ficou:
#   1. O gravador (Chatterbox) grava no maximo uns 40 s de uma vez. As falas 13 e 97 tinham 580 e 485 letras e sairam com
#      40,0 s certinhos: ele ACELEROU para caber, trocou de idioma e gemeu no fim. Agora cada FRASE e gravada sozinha
#      (pedacos de ate ~200 letras, sempre cortados no ponto final, nunca no meio da frase).
#   2. Cada frase e ESCUTADA aqui mesmo, logo depois de gravada (Whisper), e regravada com outra semente se:
#      a lingua nao for portugues, as palavras nao baterem, a velocidade sair fora do normal (a voz do Ed fala
#      uns 19 letras por segundo; acima de 23 = acelerou) ou houver som forte sem palavra (o "zumbi"), no meio ou no fim.
#   3. As frases se juntam com a pausa natural da pontuacao (ponto 0,45 s, virgula 0,25 s), com o silencio de verdade
#      entre elas. Nada e inserido no meio de uma frase (o antigo "respiro" do narracao.py picotava a fala).
# Sai: saida.wav e saida.json (o relatorio de cada frase: tentativas, nota, o que o Whisper ouviu).
import json, re, sys, time
from tom import tom  # o medidor do tom (robo-voz/tom.py)
import numpy as np, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

ref, parte, saida = sys.argv[1], int(sys.argv[2]), sys.argv[3]
arq = sys.argv[4] if len(sys.argv) > 4 else "textos.txt"
original = open(arq, encoding="utf-8").read().splitlines()[parte]

def falado(texto):
    # o roteiro escreve "Tião" normal; para a voz sair certa escreve-se "Tchião" (escolha do Ed, 03/11/2026)
    texto = texto.replace("Tiãão", "Tião").replace("TIÃO", "Tião").replace("Tião", "Tchião")
    # pronuncia escolhida pelo Ed de ouvido (04/11/2026): o roteiro escreve normal, a voz le assim
    FALA = [(r"FinMoovi", "Finmúvi"), (r"\bempresto\b", "emprésto"), (r"\b([Zz])erinho\b", r"\1érinho"), (r"\bSUV\b", "ésse u vê"),(r"\bCPF\b", "cê pê éfe"), (r"\bINSS\b", "í ene ésse ésse"), (r"\b([EeDdNn]?)esse\b", r"\1êsse"), (r"\bEsse\b", "Êsse"), (r"picapes", "pikápis"), (r"picape", "pikápi"), (r"Picape", "Pikápi"),
            (r"setecentos", "sete centos"), (r"Setecentos", "Sete centos"),
            (r"IPVA", "i pê vê á"),
            (r"quilômetros", "quilôometros"), (r"quilômetro", "quilôometro"),
            (r"opções", "ôpissões"), (r"Opções", "Ôpissões"), (r"opção", "ôpissão"), (r"Opção", "Ôpissão"),
            # Ed, 08/11/2026: «o correto é falar nótinhas (...) o certo é pão de fôrma»
            (r"notinha", "nótínha"), (r"Notinha", "Nótínha"), (r"pão de forma", "pão de fôrma"), (r"(?<![a-zà-ú])de cor(?=[:,.!?])", "de cór"),
            # Ed, 19/11/2026: «deveria ser B R, bê, érre»; «góv ponto bê érre»; «plano Cólor»; sigla soletrada letra por letra
            (r"\bb c b\b", "bê cê bê"), (r"\bgov\b", "góv"), (r"\bb r\b", "bê érre"), (r"Collor", "Cóllo"), (r"\bFGO\b", "éfe gê ó"),
            # Ed, 19/11/2026, escolhidas de ouvido: teste 1 (1, 3, 11) e teste 2 (2 «nívio», 6 «Cóllo», 8 «Finmúvi»); o Collor ainda não agrada: evitar o nome na fala: «móro», «móstro», «ní-vel», «Kólor», «sufôco»
            # Ed, 23/11/2026: «o correto pu blí ca» (o verbo; «pública», com acento, não muda)
            (r"\bpublica\b", "publíca"), (r"\bPublica\b", "Publíca"),
            # Ed, 27/11/2026: «o correto seria: Se ninguem dér» e «ele diz mêxe e o correto é méxe»
            (r"\b([Dd])er\b", r"\1ér"), (r"\b([Mm])exe\b", r"\1éxe"),
            # Ed, 27/11/2026: «ele disse eu trôco e o correto é eu tróco» e «fala fôra e o correto é fóra»
            (r"\b([Ee]u) troco\b", r"\1 tróco"), (r"\b([Ff])ora\b", r"\1óra"),
            # 27/11: reticencias faziam a voz engasgar («Tião... isso aqui»): viram virgula (ou ponto no fim)
            (r"\s*(\.\.\.|…)\s*(?=[a-zà-ú])", ", "), (r"\s*(\.\.\.|…)", "."),
            # Ed, 01/12/2026 (no 07): «diz spôiler e é spóiler»; «fala côpinho e o correto é cópinho»
            (r"\b([Ss])poiler\b", r"\1póiler"), (r"\b([Cc])opinho(s?)\b", r"\1ópinho\2"),
            # Ed, 02/12/2026 (no 08): apêrto, ródinha, vêrem, aceléram, sózinha
            (r"\b([Aa])perto(s?)\b", r"\1pêrto\2"), (r"\b([Rr])odinha(s?)\b", r"\1ódinha\2"), (r"\b([Vv])erem\b", r"\1êrem"),
            (r"\b([Aa])celeram\b", r"\1celéram"), (r"\b([Ss])ozinh([oa]s?)\b", r"\1ózinh\2"),
            # Ed, 03/12/2026: «disse gôsto e o correto é gósto» (o verbo; o sabor continua gôsto); «fala jgtrix e o correto é FGTS»
            (r"\b([Ee]u(?: não| também| sempre| até)?) gosto\b", r"\1 gósto"), (r"\bFGTS\b", "éfe gê tê ésse"),
            (r"\b([Mm])oro\b", r"\1óro"), (r"\b([Mm])ostro\b", r"\1óstro"), (r"\b([Nn])ível\b", r"\1ívio"), (r"\bsufoco\b", "sufôco")]
    for a, b in FALA: texto = re.sub(a, b, texto)
    return texto

# ---------- 1. as frases ----------
def frases(t, maxc=200):
    """corta no fim de frase; frase curta junta com a seguinte; frase longa demais corta na virgula"""
    ps = [p for p in re.split(r'(?<=[.!?:])["»”]?\s+', t.strip()) if p]
    out = []
    for p in ps:
        if len(p) > maxc + 60:  # frase enorme: corta na virgula mais perto do meio
            vs = [m.end() for m in re.finditer(r",\s", p)]
            if vs:
                c = min(vs, key=lambda x: abs(x - len(p) / 2)); out += [p[:c].strip(), p[c:].strip()]; continue
        out.append(p)
    grupos = []
    for p in out:  # 19/11 (Ed: «sem entonação de interrogação»): pergunta e exclamação gravam SOZINHAS, para a voz subir no fim
        # mas frase curtinha sozinha a voz nao aguenta («Fui!» sozinho saiu ruido, 19/11): so isola com 25 letras ou mais
        if grupos and len(grupos[-1]) + len(p) < 90 and not (forte(grupos[-1]) and len(grupos[-1]) >= 25) and not (forte(p) and len(p) >= 25): grupos[-1] += " " + p
        else: grupos.append(p)
    return grupos
def forte(t): return bool(re.search(r'[!?]["»”]?$', t.strip()))

# ---------- 2. escutar ----------
import difflib, unicodedata
from faster_whisper import WhisperModel
try:
    from num2words import num2words
except ImportError: num2words = None
def norm(s):
    if num2words:
        s = re.sub(r"(\d)\.(\d{3})(?!\d)", r"\1\2", s).replace("%", " por cento")  # 3.640 -> 3640; 40% -> 40 por cento
        s = re.sub(r"(\d+),(\d+)", lambda m: f"{m.group(1)} vírgula {m.group(2)}", s)
        s = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="pt_BR"), s.replace(".", " ").replace("R$", " reais "))
    s = unicodedata.normalize("NFKD", s.lower()); s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z ]", " ", s).split()
SR_W = 16000
NUMW = set("zero dois duas tres quatro cinco seis sete oito nove dez onze doze treze quatorze catorze quinze dezesseis dezessete dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento duzentos duzentas trezentos trezentas quatrocentos quinhentos seiscentos setecentos oitocentos novecentos mil milhao milhoes".split())
def nota(wav, sr, texto, whisper):
    """devolve (ok, motivo, dados). wav: tensor [1, n]"""
    a = ta.functional.resample(wav, sr, SR_W)[0].numpy().astype(np.float32)
    seg, info = whisper.transcribe(a, language=None, word_timestamps=True, vad_filter=False, beam_size=5)
    seg = list(seg); ws = [(w.start, w.end, w.word) for s in seg for w in s.words]
    ouviu = " ".join(s.text for s in seg).strip()
    d = {"ouviu": ouviu, "lingua": info.language, "prob": round(info.language_probability, 2), "dur": round(len(a) / SR_W, 2)}
    if info.language != "pt" or info.language_probability < 0.6: return False, f"lingua {info.language} ({info.language_probability:.2f})", d
    A, B = norm(texto.replace("Tchião", "Tião")), norm(ouviu)
    sim = difflib.SequenceMatcher(None, A, B).ratio(); d["sim"] = round(sim, 2)
    if sim < 0.82: return False, f"palavras nao batem ({sim:.2f})", d
    # 01/12/2026 (Ed, no 07: «ainda tem algumas falas que se comem, desaparecem»): o parecido de 0,82 deixava passar palavra
    # engolida. Agora nenhuma palavra de 4+ letras do texto pode sumir do que o Whisper ouviu (trocada por outra ainda passa).
    comidas = [w for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B).get_opcodes() if op == "delete" for w in A[i1:i2] if len(w) >= 4]
    if comidas: d["comidas"] = comidas; return False, f"comeu palavras ({' '.join(comidas[:4])})", d
    # 09/11: numero tem de bater EXATO (a lei 13.175 saiu "3.175" e passou com 0,95 de parecido)
    na, nb = [w for w in A if w in NUMW], [w for w in B if w in NUMW]
    if na != nb: return False, f"numero diferente ({' '.join(na)} / {' '.join(nb)})", d
    if not ws: return False, "sem palavras", d
    # energia em janelas de 20 ms
    fr = a[: len(a) // 320 * 320].reshape(-1, 320); r = np.sqrt((fr ** 2).mean(1)); voz = (r > 0.01).sum() * 0.02
    vel = len(texto) / max(voz, 0.1); d["letras_s"] = round(vel, 1)
    if len(texto) > 40 and vel > 23.0: return False, f"acelerou ({vel:.1f} letras/s)", d
    if len(texto) > 40 and vel < 13.0: return False, f"lento ou com som a mais ({vel:.1f} letras/s)", d
    # som forte sem palavra: no meio (buraco entre palavras > 0,7 s com energia) e depois da ultima palavra
    def forte(t0, t1):
        i0, i1 = int(t0 / 0.02), int(t1 / 0.02); return float((r[i0:i1] > 0.02).sum() * 0.02)
    for (s0, e0, _), (s1, e1, _) in zip(ws, ws[1:]):
        if s1 - e0 > 0.7 and forte(e0 + 0.15, s1 - 0.15) > 0.25: return False, f"som sem palavra no meio ({e0:.1f}-{s1:.1f} s)", d
    # 27/11 (Ed: «ele fala qual... fica um tempo sem falar nada e depois se o seu salario... parece que da uma engasgada»):
    # buraco MUDO entre palavras tambem reprova (o teste de cima so via buraco com barulho)
    for (s0, e0, _), (s1, e1, _) in zip(ws, ws[1:]):
        if s1 - e0 > 1.1: return False, f"buraco mudo no meio ({e0:.1f}-{s1:.1f} s)", d
    cauda = forte(ws[-1][1] + 0.15, len(a) / SR_W)
    if cauda > 0.25: return False, f"som depois da ultima palavra ({cauda:.2f} s)", d
    if forte(0, max(0, ws[0][0] - 0.15)) > 0.25: return False, "som antes da primeira palavra", d
    return True, "ok", d

# ---------- 3. aparar e juntar ----------
def aparar(w, sr):
    x = w[0].numpy(); j = int(0.02 * sr); n = len(x) // j
    r = np.sqrt((x[: n * j].reshape(n, j) ** 2).mean(1)); idx = np.where(r > 0.006)[0]
    if not len(idx): return w
    a, b = max(0, (idx[0] - 2) * j), min(len(x), (idx[-1] + 4) * j)
    y = x[a:b].copy(); k = int(0.012 * sr); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k)
    return torch.from_numpy(y).unsqueeze(0)

t0 = time.time()
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
whisper = WhisperModel("small", device="cpu", compute_type="int8")
print("MEDIDA modelos carregados em", round(time.time() - t0), "s", flush=True)
import os
EXAG_FORTE = float(os.environ.get("EXAG_FORTE") or 1.1)  # 19/11: frases com ? e ! (Ed: «assim que um humano fala de verdade»)
EXAG = float(os.environ.get("EXAG") or 0.8)  # expressao 0.8: fala mais animada e uns 3% mais rapida, aprovada pelo Ed a 18/11 (amostra 6)
RODADA = 7919 * (int(os.environ.get("GITHUB_RUN_ID", "0")) % 1000)  # cada rodada nova tenta outras sementes (regravar uma fala nao repete a mesma voz ruim)
rel, pedacos = {"parte": parte, "frases": []}, []
fs = frases(original)
for k, fr in enumerate(fs):
    melhor = None
    for tent in range(5):
        torch.manual_seed(1000 * parte + 17 * k + tent + RODADA)
        # pergunta e exclamação: mais emoção (exaggeration maior) e cfg menor, que segura o ritmo (sem acelerar)
        ex, cf = (EXAG_FORTE, 0.35) if forte(fr) else (EXAG, 0.5)
        w = m.generate(falado(fr), language_id="pt", audio_prompt_path=ref, exaggeration=ex, cfg_weight=cf, temperature=0.8)
        ok, motivo, d = nota(w, m.sr, falado(fr), whisper)
        if ok and forte(fr):  # 19/11 (Ed: «no automático como vamos resolver isso?»): pergunta tem de subir, espanto tem de variar
            tok, d["tom"], tm = tom(w[0].numpy(), m.sr, fr)
            if not tok: ok, motivo = False, tm
        print(f"  frase {k + 1}/{len(fs)} tentativa {tent + 1}: {motivo} | {d.get('ouviu', '')[:90]}", flush=True)
        pontos = (2 if ok else 0) + d.get("sim", 0) + d.get("tom", 0)  # sem nenhuma boa: fica a de tom mais forte
        if melhor is None or pontos > melhor[0]: melhor = (pontos, w, ok, motivo, d, tent + 1)
        if ok: break
    _, w, ok, motivo, d, nt = melhor
    rel["frases"].append({"texto": fr, "ok": ok, "motivo": motivo, "tentativas": nt, **d})
    pedacos.append((aparar(w, m.sr), fr))
sr = m.sr; partes = []
for i, (w, fr) in enumerate(pedacos):
    partes.append(w)
    if i < len(pedacos) - 1:
        pausa = 0.45 if re.search(r'[.!?:]["»”]?$', fr) else 0.25
        partes.append(torch.zeros(1, int(pausa * sr)))
tudo = torch.cat(partes, dim=1)
ta.save(saida, tudo, sr)
rel["ok"] = all(f["ok"] for f in rel["frases"]); rel["dur"] = round(tudo.shape[1] / sr, 2)
json.dump(rel, open(saida.rsplit(".", 1)[0] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"MEDIDA parte {parte}: {rel['dur']} s, {len(fs)} frases, {'TUDO OK' if rel['ok'] else 'COM AVISO'} em {time.time() - t0:.0f} s", flush=True)
