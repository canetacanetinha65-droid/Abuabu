# Abuabu — REDECAMERA

Jogo de combate AR servido como site estático: https://abuabu-honta7yd.manus.space

O jogo usa Tailwind, Font Awesome, Tone.js e Firebase via CDN. O HTML espera as variáveis de configuração Firebase do ambiente em que foi criado; elas não estão incluídas no arquivo enviado. Sem configurar Firebase, login e partidas online podem não funcionar. O jogo solicita acesso à câmera durante o uso.

Para testar localmente: `python3 -m http.server 3000 --directory public`.
