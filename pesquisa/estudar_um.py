# (27/11/2026, modelagem: canal-dark modelagem.md)
# Estuda UM video-modelo: texto com minutos, dados, comentarios, capa. Uso: python estudar_um.py NN VIDEO_ID
import re, json, sys, os, subprocess, urllib.request
sys.path.insert(0, '.')
from fabrica import google as G
NN, VID = sys.argv[1], sys.argv[2]
O = f'pesquisa/modelos/{NN}'; os.makedirs(O, exist_ok=True)
(subprocess.run if not [f for f in os.listdir(O) if f.endswith(".vtt")] else (lambda *a, **k: None))(["yt-dlp", "--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "pt-orig,pt.*,en-orig,en", "--sub-format", "vtt", "-o", f"{O}/modelo.%(ext)s", f"https://youtu.be/{VID}"], capture_output=True)
vtt = [f for f in os.listdir(O) if f.endswith('.vtt')]
linhas, ant = [], ''
for b in open(f'{O}/{vtt[0]}', encoding='utf-8').read().split('\n\n'):
    m = re.search(r'(\d\d):(\d\d):(\d\d)\.\d+ -->', b)
    if not m: continue
    s = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
    for l in b.split('\n')[1:]:
        l = re.sub(r'<[^>]+>', '', l).strip()
        if l and l != ant and '-->' not in l: linhas.append((s, l)); ant = l
txt, cur = [], -1
for s, l in linhas:
    if s // 30 != cur: cur = s // 30; txt.append(f'\n[{s // 60:02d}:{s % 60:02d}] ')
    txt.append(l + ' ')
open(f'{O}/texto.txt', 'w', encoding='utf-8').write(''.join(txt))
v = G.api(f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,contentDetails&id={VID}')['items'][0]
json.dump(v, open(f'{O}/dados.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
c = G.api(f'https://www.googleapis.com/youtube/v3/commentThreads?part=snippet&order=relevance&maxResults=100&videoId={VID}')
cs = sorted([(i['snippet']['topLevelComment']['snippet']['likeCount'], i['snippet']['topLevelComment']['snippet']['textOriginal'].replace('\n', ' ')) for i in c['items']], reverse=True)
open(f'{O}/comentarios.txt', 'w', encoding='utf-8').write('\n'.join(f'{a} | {b}' for a, b in cs))
urllib.request.urlretrieve(f'https://i.ytimg.com/vi/{VID}/maxresdefault.jpg', f'{O}/capa.jpg')
print(v['snippet']['title'], v['statistics'], v['contentDetails']['duration']); print(v['snippet'].get('tags'))
