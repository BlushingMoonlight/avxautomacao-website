# Fluxo: o que a AVX diz de si para fora

Para o Jean e para quem mexe no conhecimento. A AVX não tem servidor, banco nem API: ela publica fatos na Maria e não recebe
nada (DEC-256 e DEC-281). O formulário e a conversa do site são portas da Maria.

```mermaid
flowchart LR
  C[maria/conhecimento.md<br/>muda só por PR] -->|no PR, --faq| F[as perguntas do Início]
  C -->|no Merge, a Action Publicar na Maria| M[a Maria guarda o texto, os fatos e as aberturas]
```

| Passo | O que entra | O que sai | Toques do Jean |
| --- | --- | --- | --- |
| Mudar um fato | o PR com o conhecimento | as perguntas do Início, no mesmo PR | nenhum além do ok |
| Publicar | o Merge | o texto, os 14 fatos (o último é o texto do Mordomo, DEC-282) e as 6 aberturas na Maria, com a prova do GitHub no lugar de uma chave (DEC-280); a Maria recusou, a Action fica vermelha | nenhum |

- **O que é fato e o que é conduta:** o fato mora aqui; quantas perguntas fazer, quando oferecer a reunião e o tom são do
  manual da Maria. O `scripts/fronteira.mjs` acusa roteiro no conhecimento.
- **O que o site e a Action mandam:** o `scripts/fronteira.mjs` confere que os campos e a prova de quem envia cabem no
  contrato da Maria, que é público no repositório dela.
