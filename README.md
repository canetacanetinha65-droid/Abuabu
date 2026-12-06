# Abuabu — RRT 3D: Cidade de Prazeres

Site estático que publica o jogo **RRT 3D — Cidade de Prazeres**, feito pelo **Studio E**.

Site online: https://abuabu-honta7yd.manus.space

- `public/index.html` — o jogo completo (Three.js r128 + PeerJS via CDN), em tela cheia.
- `public/sobre.html` — página de apresentação com instruções de controle e modos de jogo.
- `public/capa.jpg` — arte de capa usada no site e nas prévias de compartilhamento.
- `public/manus-routes.json` — rotas do site.
- `scripts/inject-meta.py` — injeta os metadados de compartilhamento no `<head>` do jogo.

## Rodar localmente

```bash
python3 -m http.server 3000 --directory public
```

Abra http://localhost:3000.

## Publicação

Site estático: nenhum passo de build (`command: "true"`, saída em `public/`).
O jogo precisa de internet para carregar o Three.js e o PeerJS dos CDNs.
