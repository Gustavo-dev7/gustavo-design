# Portfólio — Gustavo

Site estático de portfólio (artes esportivas e comerciais). Sem backend, sem banco, sem formulário: nada do visitante é coletado.

## Abrir no VS Code
1. Abra esta pasta no VS Code.
2. Instale a extensão **Live Server** e clique em "Go Live" no `index.html`, ou rode:
   `npx serve .`

## Publicar (Vercel)
1. Suba a pasta para um repositório no GitHub (sem `.env`, não há segredo nenhum aqui).
2. Na Vercel: **Add New → Project → Import** o repositório. Framework: **Other**. Sem build command.
3. Deploy. O `vercel.json` já aplica os cabeçalhos de segurança.

## Segurança aplicada
- **CSP** (Content-Security-Policy): só carrega recurso do próprio site e das fontes do Google; bloqueia script, iframe e formulário externos.
- **X-Frame-Options: DENY** — ninguém embute o site em iframe (anti-clickjacking).
- **X-Content-Type-Options: nosniff**, **Referrer-Policy** restrita, **Permissions-Policy** sem câmera/microfone/localização, **HSTS** na Vercel.
- Links externos com `rel="noopener noreferrer"`.
- Nenhuma chave, token ou dado pessoal no código. Contato público por WhatsApp e Instagram.

## Editar
Preços e textos estão no `index.html`; as imagens ficam na pasta `assets/`. Para trocar uma arte, substitua o arquivo correspondente.

## Versão sem preços (/bio)

`bio/index.html` é gerado a partir do `index.html`. Depois de mudar o site, rode `python3 gerar-bio.py`.
