# Fluxo: arquitetos e incorporadoras

Como quem projeta e quem constrói chega à reunião, sem visual (o passo 1 do método). O Jean aprovou as duas páginas em
01/01/2027, no plano de melhorias da AVX (DEC-284).

```mermaid
flowchart TD
  G["Google, link mandado ou indicação"] --> A
  G --> I
  M["Menu, rodapé ou Início (Para quem projeta)"] -- "1 toque" --> A["/arquitetos/<br/>o que o escritório recebe, as fases, quem responde por quê, os documentos, os guias"]
  M -- "1 toque" --> I["/incorporadoras/<br/>o que deixar pronto, o que o morador escolhe, o caminho, o suporte, o que se combina"]
  A -- "1 toque, sem cadastro" --> P["Os dois PDFs: AVX para arquitetos e Ficha técnica"]
  I -- "1 toque" --> P2["Os documentos, na página dos arquitetos"]
  P2 --> P
  A -- "Marcar a reunião, 1 toque" --> F["O formulário do Início,<br/>com Arquiteto ou designer já escolhido"]
  I -- "Marcar a reunião, 1 toque" --> F2["O formulário do Início,<br/>com Incorporadora já escolhido"]
  P -- "o link do AVX para arquitetos" --> F
  P -- "o link da Ficha técnica" --> F3["O formulário do Início,<br/>sem tipo escolhido"]
  F --> E["A Maria recebe, como hoje"]
  F2 --> E
  F3 --> E
```

- **Os toques:** de qualquer página, 1 até a página certa (2 pelo menu do celular e do iPad em pé) e mais 1 até o PDF aberto ou até o formulário, já com o tipo
  escolhido. A pessoa pode trocar o tipo, e o resumo do simulador continua valendo mais que ele.
- **A ordem na página dos arquitetos:** o que é e a chamada; o que o escritório recebe; as fases do projeto; quem responde
  por cada parte; os documentos; os guias; a chamada de novo.
- **A ordem na das incorporadoras:** o que é e a chamada; o que deixar pronto em cada unidade; o que o morador escolhe
  depois; o caminho do empreendimento; o suporte depois das chaves; o que se combina na reunião; os documentos; a chamada.
- **De onde vem cada frase:** do material de vendas e do conhecimento da Maria (R-015, R-027, R-028, R-030, R-034, R-035,
  R-045 e R-048). Quantas unidades forem, a AVX atende (DEC-286). O que ela ainda não publicou (o porte do empreendimento, o prazo, o preço) não é prometido: está em "O que
  se combina na reunião".
- **Os PDFs abertos:** são os mesmos que a equipe manda. Ficam fora da busca; quem chega pelo Google chega à página.
- **Dados:** as duas páginas não pedem nem guardam nada, não têm JavaScript, Google Analytics nem cookies. O formulário sabe
  de onde a pessoa veio só pelo endereço da página anterior, que o navegador já informa, e manda os mesmos campos de antes.
- **Na busca:** as duas entram no sitemap, e o guia [`/guias/o-que-muda-o-preco-da-automacao/`](../../guias/_fonte/o-que-muda-o-preco-da-automacao.md)
  responde a quem procura preço, sem nenhum valor da AVX.
