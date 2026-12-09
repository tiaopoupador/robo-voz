# O robô do Tião Poupador (fábrica de vídeos)

Pedido do Ed (05/11/2026): «o robô que vai gerar os vídeos, igual temos no FinMoovi», **na nuvem**, **sem gastar dinheiro** por enquanto.
Calendário: domingo 17h e quarta 18h (Brasília). O Ed gera à mão só o que sai melhor fora (meta.ai e Flow), pelo e-mail.

## Onde roda
- **Nuvem:** o repositório público `tiaopoupador/robo-voz` (GitHub Actions, grátis em repositório público).
  - Vai aberto: o código (`fabrica/`, `render/src`), as músicas (CC BY), os sons (CC0 e sintetizados), os emojis.
  - Vai **cifrado** (senha `VOZ_SENHA`): o banco do canal (personagens, imagens, clipes) e os clipes do FinMoovi, em `cofre/banco.enc.*`.
  - As chaves ficam nos segredos do GitHub: CLOUDFLARE_TIAO, CLOUDFLARE_TIAO_CONTA, YT_ID, YT_SEGREDO, YT_TOKEN, CLAUDE_TIAO, VOZ_SENHA, APEXI_TEAM_CHAVE.
  - Para enviar mudanças: `./fabrica/para-nuvem.sh` (só refaz o cofre quando o banco muda).
- **Google Drive do canal** (`tiaopoupador@gmail.com`), pasta `Tiao Poupador/`:
  - `referencia/` as fotos dos personagens para o Ed anexar;
  - `entrada/video-NN/` onde o Ed salva o que gerou (`CAPA.jpg`, `M01-a.jpg`, `F01.mp4`...);
  - `robo/video-NN/` o que o robô guarda (img/ da Cloudflare, narração, tempos das palavras, o vídeo pronto, publicado.json).
- A autorização Google (YouTube + Drive + Gmail) é a `YT_TOKEN` (`youtube/autorizar.py`, feita a 06/11).

## As peças (todas aceitam o número do vídeo, ex.: 02)
| peça | faz |
|---|---|
| `videos/vNN/cenas.py` | o vídeo inteiro em dados: cenas por fala (gatilho, tipo, conteúdo), quem gera cada imagem (`cf` Cloudflare, `meta`/`flow` o Ed, com plano B), climas da trilha (CLIMA), sons (AMB), capa, título, descrição, tags |
| `narracao.py` | abre os pedaços da voz (GitHub, cifrados), confere ouvindo (Whisper) e junta. Fala de 40 s = defeito do gravador |
| `palavras.py` | tempo de cada palavra (Whisper) |
| `sincronia.py` | junta o texto do roteiro com os tempos; acha gatilhos, inclusive números por extenso |
| `imagens.py` | Cloudflare grátis, para perto do limite do dia (10.000 pontos, ~110 a 130 por imagem). `--drive` guarda no Drive |
| `pedidos.py` + `correio.py` | o e-mail para o Ed com os pedidos padronizados (capa, meta.ai, Flow) e onde salvar |
| `team.py` | a porta dos robôs do Apexi Team (chave `APEXI_TEAM_CHAVE`): `pedidos.py NN --enviar` cria a tarefa `tiao-vNN-imagens` uma vez (um passo por arquivo), `montar.py` baixa os anexos, `publicar.py` deixa o recado e fecha. E-mail de reserva até 20/11/2026 |
| `drive.py` | pastas, subir, baixar tudo no dia da montagem |
| `montar.py` | tempos, trilha por clima (com corte para o silêncio), sons, legendas, prova de mesa, `render/public/vNN/props.json` |
| `descricao.py` | `capas/video-NN/YOUTUBE.md` com capítulos medidos na voz, fontes e créditos das músicas |
| `banco.py` | o BANCO do Drive (`banco/capas`, `cenas`, `cenarios`, `objetos`, `clipes`), nome `<categoria>_<quem>_<o-que>_vNN-<codigo>`, ficha única `banco/CATALOGO.csv`; `procurar()` acha lugar vazio e objeto para reaproveitar (nunca dos 3 vídeos anteriores); `banco_arrumar.py` arrumou o banco antigo a 09/12 |
| `comentarios.py` | de hora em hora (`comentarios.yml`): primeiro comentário do canal em cada vídeo público (fixar é à mão), respostas com a voz do Tião (Claude Sonnet 5.5, ~US$ 0,003 cada, teto 8 por rodada, com 45 a 150 s entre elas, só depois de 15 a 90 min do comentário, sem repetir as 40 últimas), spam para revisão, o delicado e os pedidos de tema no resumo do dia no Team. Caderno no Drive (`robo/comentarios.json`) |
| `temas.py` | seg e qui (`temas.yml`): **o tema é do robô** (regra do Ed, 06/11). Mantém 4 vídeos marcados à frente: candidatos = vídeos longos dos canais vigiados com até 30 dias e 20 mil+ views (senão os maiores de sempre), reveza os canais, nunca repete modelo; o Claude adapta (título nosso, história do Tião). Grava em `agenda.py` (Drive `robo/agenda.json`) e avisa o Ed por e-mail |
| `agenda.py` | a agenda (em produção + calendário) mora no Drive, para os robôs da nuvem escreverem |
| `posts.py` | toda segunda 7h de Brasília (`posts.yml`): os 7 posts da semana (seg: vídeo de domingo, ter: enquete, qua: aviso 18h, qui: vídeo de quarta, sex: quiz, sáb: comunidade ou caderno do Tião, dom: aviso 17h), imagens do Tião na Cloudflare, tarefa no Team. Datas e temas em `agenda.json` (`calendario`). O Ed agenda no Studio (a API não cria posts) |
| `publicar.py` | guarda no Drive, prepara a capa, agenda no YouTube e manda e-mail. **Sem capa não sobe** |
| `render/src/nuvem.ts` | a composição "Video" que recebe os dados de fora |

## As rotinas da nuvem (`robo-voz/.github/workflows/`)
- `voz-teste.yml`: grava a voz (uma fala por máquina).
- `imagens.yml`: de 2 em 2 horas manda os pedidos ao Team (uma vez por vídeo) e gera as imagens que faltam dos vídeos em `fabrica/agenda.json` (`em_producao`).
- `video.yml`: montar, gerar em 16 pedaços ao mesmo tempo (uns 4 a 10 min cada), juntar, publicar. Teste completo a 06/11: 21 min 30 s, deu certo.

## Ainda falta (06/11/2026)
1. Escritor de roteiro (Claude, crédito `CLAUDE_TIAO`) com provas automáticas e o revisor "diretor chato".
2. Revisor de imagens (Claude olha cada imagem: mãos, olhos, rosto dentro de objeto, personagem certo) e apaga as ruins para gerar de novo.
3. O calendário automático (quem dispara cada etapa em cada dia) e o lembrete na véspera do prazo do Ed.
4. Real-ESRGAN na nuvem (hoje a capa usa aumento normal se o programa não rodar).
5. O montador ainda não procura no banco do Drive antes de pedir imagem nova (próximo passo para gastar menos).
6. O banco cresce no histórico do repositório a cada mudança do cofre: mover o banco para o Drive quando passar de ~1 GB.

## O elenco do bairro (07/11/2026)
- `fabrica/elenco.json`: a turma (Tião, Sandra, Marcos, Valéria, Dona Cida, Jéssica, Rafa, Seu Lourival, Patrícia), com a letra de cada um nas cenas (T, R, N, V, C, J, A, L, P), a ficha, o visual (para os prompts) e os temas que cada um puxa.
- `fabrica/temas.py` escolhe quem entra em cada vídeo (campo `elenco` no calendário). Sandra e Marcos: no máximo 1 de cada 3. Valéria: participação de novela em quase todo vídeo.
- `fabrica/fichas.py`: os pedidos das fichas (Team `tiao-elenco-fichas` + e-mail). Quando o Ed gerar: `python fabrica/fichas.py --baixar` e depois `bash fabrica/para-nuvem.sh` (refaz o cofre). Só então a Cloudflare usa o personagem.
