# Abuabu — REDECAMERA

Jogo de combate AR servido como site estático: https://abuabu-honta7yd.manus.space

O jogo usa Tailwind, Font Awesome, Tone.js e Firebase via CDN. O jogador entra apenas com um nome, salvo neste navegador, sem senha ou conta. O treino local funciona sem Firebase; salas online dependem da configuração Firebase, que não veio no HTML enviado. O jogo solicita acesso à câmera durante o uso.

Para testar localmente: `python3 -m http.server 3000 --directory public`.
