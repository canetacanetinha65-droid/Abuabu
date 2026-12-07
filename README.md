# Abuabu — RRT 3D: Festival do Grau

Site de jogo estático: **https://abuabu-honta7yd.manus.space**

- `public/index.html` — jogo 3D completo em arquivo único, sem fotos ou imagens adicionais.
- `public/manus-routes.json` — rota pública do jogo.
- Three.js r128 e PeerJS 1.5.4 são carregados via CDN; o navegador precisa de internet.

Para rodar localmente:

```bash
python3 -m http.server 3000 --directory public
```
