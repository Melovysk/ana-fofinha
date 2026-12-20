# Ana Fofinha

Buquê em pixel art com animação de abertura, brisa contínua e cartão interativo.

- **Site publicado (GitHub Pages):** https://melovysk.github.io/ana-fofinha/
- **Arquivo principal:** `pixel-art.html` (edite `MENSAGEM` e `ASSINATURA` no topo do `<script>`)

## Deploy automático (CI/CD)

Qualquer push na branch `main` executa o workflow `.github/workflows/deploy.yml`, que faz o build com **MkDocs** (sincronizando `pixel-art.html` para a página inicial `index.html`) e publica automaticamente na branch `gh-pages` via `mkdocs gh-deploy`.

## Deploy manual com MkDocs

```bash
mkdocs gh-deploy --force
```
