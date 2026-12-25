# Como contribuir

Sugestões entram por issue ou pull request, uma ferramenta de cada vez.

## O que entra

- Resolve um problema recorrente de quem programa.
- Tem URL pública, com HTTPS, que dá para avaliar sem criar conta.
- Cabe em uma frase que diz o que resolve.
- Não repete um item da lista. Se faz o mesmo que outro, diga por que é melhor.

## O que fica de fora

- Link de afiliado, encurtado ou com rastreio (`utm_*`, `ref`, `source`, `ocid` e parecidos).
- Projeto abandonado, fora do ar ou que ainda não funciona.
- Texto de propaganda. A descrição diz o que a ferramenta faz, não que ela é a melhor.

Você trabalha no produto ou é o autor? Pode sugerir, mas diga isso no texto.

## Formato

Uma linha na tabela da categoria mais próxima, em português e com ponto final:

```markdown
| [ASDF Version Manager](https://asdf-vm.com/) | Múltiplas versões de linguagens e ferramentas via CLI. |
```

## Antes de abrir o pull request

```bash
python -m pip install -r requirements-dev.txt
pytest tests/ -v
```

O teste aponta o número da linha quando o formato, o HTTPS, a URL repetida ou o rastreio não passam.

Quem decide o que entra é o mantenedor, pelos critérios acima. Uma sugestão bem formatada pode não entrar.
