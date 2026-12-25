# Arquitetura do Abuabu

## Aplicação
Site estático de página única, servido a partir de `public/`; a rota `/` abre `public/index.html`. O projeto não ativa servidor ou banco gerenciado.

## Jogo
`public/index.html` contém o jogo Corta Giro fornecido pelo usuário: interface HTML/CSS adaptada a dispositivos móveis e cena 3D procedural em Three.js. Three.js r128 é carregado pelo CDN `cdnjs.cloudflare.com`. O código do jogo persiste estado em `localStorage` do navegador (chave `cortagiro`). Música via YouTube é uma opção do próprio jogo e carrega conteúdo externo somente quando solicitada pelo jogador.

Uma imagem fotográfica original hospedada no Managed Storage público (`/manus-storage/public/async-images/AjLbI5wZjOXZxMawQPk2rn/image-1.webp`) aparece no fundo da tela inicial, sob uma camada escura para manter o menu legível. A cena 3D continua sendo exibida no jogo após iniciar. Não há página de capa separada. O recurso “MODO ONLINE” no HTML entregue é somente um aviso; multiplayer e salas ainda não estão implementados. O jogo não usa Firebase atualmente.

## Publicação
O build estático usa `build.command: true` com saída `public`. `public/manus-routes.json` declara apenas `/`. O modo de hospedagem permanece público e a publicação automática segue desligada; publicação manual é necessária para alterações futuras entrarem no ar.
