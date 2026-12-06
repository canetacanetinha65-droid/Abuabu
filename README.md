# Abuabu — RRT 3D: Cidade de Prazeres

Site estático que publica o jogo **RRT 3D — Cidade de Prazeres**, feito pelo **Studio E**.

**Jogue agora:** https://abuabu-honta7yd.manus.space

- `index.html` — o jogo completo (Three.js r128 + PeerJS via CDN), em tela cheia.
- `sobre.html` — página de apresentação com instruções de controle e modos de jogo.
- `capa.jpg` — arte de capa usada no site e nas prévias de compartilhamento.
- `manus-routes.json` — rotas do site.
- `scripts/inject-meta.py` — injeta os metadados de compartilhamento no `<head>` do jogo.

## Rodar localmente

```bash
python3 -m http.server 3000 --directory .
```

Abra http://localhost:3000.

## Publicação

Site estático: nenhum passo de build (`command: "true"`, saída na raiz).
O jogo precisa de internet para carregar o Three.js e o PeerJS dos CDNs.

## GitHub Pages (opcional)

Os arquivos do site já ficam na raiz do repositório, prontos para o Pages:
**Settings → Pages → Source: Deploy from a branch → Branch: `main` → Folder: `/ (root)` → Save**.
O endereço fica https://canetacanetinha65-droid.github.io/Abuabu/.
