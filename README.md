# Awesome Tools

<p align="center">
  <img src="docs/readme/hero.png" alt="Banner ilustrativo do Awesome Tools (mockup com dados fictícios)" width="100%">
</p>

**Uma coleção curada de ferramentas, utilitários e recursos de estudo para quem desenvolve software.**

Não é um dump de links: cada item tem URL pública e uma frase dizendo o que resolve. A lista
é curta de propósito — entra o que dá para recomendar, sai o que virou página morta.

[![Validate](https://github.com/juninmd/awesome-tools/actions/workflows/central-validate.yml/badge.svg)](https://github.com/juninmd/awesome-tools/actions/workflows/central-validate.yml)
[![Central Security](https://github.com/juninmd/awesome-tools/actions/workflows/central-security.yml/badge.svg)](https://github.com/juninmd/awesome-tools/actions/workflows/central-security.yml)
[![Security Scanning](https://github.com/juninmd/awesome-tools/actions/workflows/security.yml/badge.svg)](https://github.com/juninmd/awesome-tools/actions/workflows/security.yml)
[![SAST](https://github.com/juninmd/awesome-tools/actions/workflows/sast.yml/badge.svg)](https://github.com/juninmd/awesome-tools/actions/workflows/sast.yml)

## Índice

- [Como a lista é curada](#como-a-lista-é-curada)
- [Estrutura e testes](#estrutura-e-testes)
- [Desenvolvimento & produtividade](#desenvolvimento--produtividade)
- [APIs & backend](#apis--backend)
- [Design, mídia & front-end](#design-mídia--front-end)
- [Aprendizado & estudos](#aprendizado--estudos)
- [Utilitários](#utilitários)
- [Sistema & desktop](#sistema--desktop)
- [Diversos](#diversos)
- [Como sugerir uma ferramenta](#como-sugerir-uma-ferramenta)
- [Manutenção e CI](#manutenção-e-ci)
- [Licença](#licença)

## Como a lista é curada

- **Utilidade antes de novidade:** resolve um problema recorrente de quem programa.
- **URL pública e estável:** link quebrado ou que exige login para ser avaliado fica de fora.
- **Uma linha basta:** se não dá para explicar em uma frase, o item ainda não está claro.
- **Sem duplicata e sem link de afiliado:** fica o que tem menos atrito e nenhuma monetização.

## Estrutura e testes

O produto é o próprio `README.md`; não há aplicação executável. Os testes em Python
(`pytest` + `flake8`) validam o catálogo e a postura de segurança do repositório:

| Caminho | Responsabilidade |
| :--- | :--- |
| `README.md` | catálogo curado em tabelas Markdown |
| `tests/test_readme_catalog.py` | formato das linhas, HTTPS, URLs duplicadas, parâmetros de rastreio e lista não vazia |
| `tests/test_security.py` | `.gitignore`, varredura de segredos, `SECURITY.md`, pin de Actions por SHA e `AGENTS.md` |
| `.github/workflows/` | CI e segurança (`central-validate.yml`, `central-security.yml`, `security.yml`, `sast.yml`, `comments-scan.yml`) |
| `docs/readme/` | imagens ilustrativas do README (`hero.png` e `catalog.png`) |

## Desenvolvimento & produtividade

| Recurso | Descrição |
| :--- | :--- |
| [Linear](https://linear.app) | Projetos e tarefas para times de software. |
| [Insomnia](https://insomnia.rest/) | Cliente REST e GraphQL para testar APIs. |
| [Sourcegraph](https://sourcegraph.com/search) | Busca de código em vários repositórios. |
| [ASDF Version Manager](https://asdf-vm.com/) | Múltiplas versões de linguagens e ferramentas via CLI. |
| [Volta](https://volta.sh/) | Versões de ferramentas JavaScript por projeto. |
| [15 VS Code Shortcuts](https://betterprogramming.pub/15-useful-vscode-shortcuts-to-boost-your-productivity-415de3cb1910) | Atalhos do VS Code para produtividade. |
| [Prioritize](https://prioritize.songthamtung.com/#) | Priorização de tarefas pela Matriz de Eisenhower. |

## APIs & backend

| Recurso | Descrição |
| :--- | :--- |
| [EverSQL](https://www.eversql.com/) | Otimização de consultas SQL. |
| [Frontegg](https://frontegg.com/) | Autenticação e gestão de usuários como serviço. |
| [Correlation ID in Node.js](https://medium.com/@evgeni.kisel/add-correlation-id-in-node-js-applications-fde759eed5e3) | Como propagar Correlation ID em Node.js. |
| [MedusaJS](https://www.medusajs.com/#products) | Base de e-commerce open source em Node.js. |

## Design, mídia & front-end

| Recurso | Descrição |
| :--- | :--- |
| [Ray.so](https://ray.so/) | Imagens de trechos de código. |
| [Poet.so](https://poet.so/) | Imagens de posts do Twitter/X e LinkedIn. |
| [Responsively App](https://responsively.app/) | Testa várias larguras de tela ao mesmo tempo. |
| [Yellow Brick React Road](https://javascript.plainenglish.io/creating-your-first-portfolio-website-following-the-yellow-brick-react-road-925dadfa1bc1) | Tutorial de portfólio em React. |

## Aprendizado & estudos

| Recurso | Descrição |
| :--- | :--- |
| [Roadmap.sh](https://roadmap.sh/) | Trilhas visuais de estudo. |
| [DevDocs](https://devdocs.io/) | Documentação de várias tecnologias, com modo offline. |
| [30 Seconds of Code](https://www.30secondsofcode.org/) | Trechos curtos de código. |
| [Learn X in Y Minutes](https://learnxinyminutes.com/) | Sintaxe de linguagens em uma página. |
| [DIO](https://www.dio.me/) | Cursos de programação. |
| [Boas Práticas de Programação](https://dev.to/stanley/boas-praticas-de-programacao-3hl9) | Artigo sobre organização de código. |
| [5 Daily Resources for Web Devs](https://dev.to/danytulumidis/5-daily-resources-for-web-developers-1dgg) | Fontes para acompanhar o ecossistema web. |

## Utilitários

| Recurso | Descrição |
| :--- | :--- |
| [Regex101](https://regex101.com/) | Testa e explica expressões regulares. |
| [Crontab Cronhub](https://crontab.cronhub.io/) | Editor visual de expressões cron. |
| [Namae](https://namae.dev/) | Disponibilidade de nomes em domínios e redes. |
| [CodeBeautify](https://codebeautify.org/) | Formata, converte e valida código. |
| [Myki Password Manager](https://addons.mozilla.org/en-US/firefox/addon/myki-password-manager/) | Senhas no Firefox. |

## Sistema & desktop

| Recurso | Descrição |
| :--- | :--- |
| [Brave Browser](https://brave.com/) | Navegador com bloqueio de anúncios. |
| [WebCatalog](https://webcatalog.app/) | Sites como apps de desktop. |
| [Notepads](https://github.com/JasonStein/Notepads) | Editor de texto com abas para Windows. |
| [ModernFlyouts](https://www.microsoft.com/pt-br/p/modernflyouts-preview/9mt60qv066rp?ocid=badge&rtc=1&activetab=pivot:overviewtab) | Flyouts de volume e brilho do Windows. |
| [Rainmeter](https://www.rainmeter.net/) | Widgets para a área de trabalho. |
| [f.lux](https://justgetflux.com/) | Temperatura de cor conforme o horário. |

## Diversos

Itens que não são ferramentas de desenvolvimento e ficaram do acervo original.

| Recurso | Descrição |
| :--- | :--- |
| [Programmer Humor](https://programmerhumor.io/) | Memes de programação. |
| [Livros de Tênis](https://blog.lptennis.com/livros-que-todo-amante-do-tenis-deveria-ler/) | Livros sobre tênis. |

## Como sugerir uma ferramenta

Use o [formulário de sugestão](https://github.com/juninmd/awesome-tools/issues/new?template=sugerir-ferramenta.yml) ou abra um
pull request com **uma linha** na tabela da categoria mais próxima. O [CONTRIBUTING.md](CONTRIBUTING.md) diz o que entra e
o que fica de fora. O formato é o dos itens existentes:

```markdown
| [ASDF Version Manager](https://asdf-vm.com/) | Múltiplas versões de linguagens e ferramentas via CLI. |
```

PRs passam pelos workflows **Validate** e **Security Scanning**. As checagens locais:

```bash
python -m pip install -r requirements-dev.txt
pytest tests/ -v
flake8 tests/ --max-line-length=120 --ignore=E501,W503
```

## Manutenção e CI

| Workflow | Quando roda | O que faz |
|---|---|---|
| `central-validate.yml` | pull request | validação do reusable `juninmd/base-actions` |
| `central-security.yml` | push em `master`, manual | varredura de segurança do reusable |
| `security.yml` | push/PR em `main`/`master`, manual | TruffleHog, `pytest tests/test_security.py` e `flake8 tests/` |
| `sast.yml` | push em `main`/`master`, manual | Semgrep, sem bloquear (`fail-semgrep: false`) |
| `comments-scan.yml` | eventos de issues/comentários/reviews, manual | varredura de segredos em issues, PRs, comentários e reviews (`juninmd/base-actions`) |

## Imagens

> [!NOTE]
> **Mockups ilustrativos.** As telas abaixo foram geradas em HTML com dados fictícios (Playwright) e não são capturas de uma instalação real.

<p align="center">
  <img src="docs/readme/catalog.png" alt="Catálogo curado — mockup ilustrativo com dados fictícios" width="100%">
  <br>
  <sub>Catálogo curado — dados fictícios.</sub>
</p>


## Licença

O repositório **não tem arquivo de licença**. O README anterior exibia um badge MIT, mas não
há texto que sustente esses termos; para reutilizar a lista, combine com o autor.
