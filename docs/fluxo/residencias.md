# Fluxo: as residências

Como a pessoa vê as residências, do cartão no Início à página de cada uma, sem visual (o passo 1 do método). Pedido do Jean em
28/12/2026 (DEC-275).

```mermaid
flowchart TD
  I["Início: Algumas residências<br/>(seis cartões com foto; a valorização e a fonte)"] -- "1 toque no cartão (Ver o exemplo)" --> P["A página da residência<br/>(a sala na tela inteira, o nome, o tipo e a cidade)"]
  P -- "1 toque numa cena" --> C["As luzes da sala mudam, e uma linha diz o que ficou aceso"]
  C --> P
  P --> D["Um dia num apartamento assim: quatro momentos"]
  D --> S["O segundo ambiente"]
  S --> R["Marcar a reunião<br/>(o formulário do Início)"]
  R --> N["A próxima residência"]
  N -- "1 toque" --> P
```

- **O cartão inteiro é o toque**, e funciona no teclado. No celular, a fila desliza para o lado, com a ponta do próximo à vista e
  "1 de 6"; o gesto para cima ou para baixo, mesmo sobre ela, é o da página.
- **As cenas** são três por sala, próprias do lugar. A primeira já vem acesa. Sem JavaScript, a sala aparece acesa, sem os botões.
- **A foto é a estrela:** nada escrito sobre ela nos cartões, fora a etiqueta "Imagem ilustrativa", a mesma em toda imagem das páginas; na página, só o canto atrás do
  texto escurece e, no celular, o texto fica embaixo dela.
- **O que é real e o que é exemplo:** a AVX automatizou as seis, e o Início diz isso ao lado de "As imagens são ilustrativas". O nome, o tipo e a cidade são reais. As imagens, as cenas e o dia são imaginados, e a página
  diz isso no alto, junto da imagem. Nada afirma o que foi instalado ali, medida, morador, prazo nem economia, nem sugere vínculo
  com construtora, arquiteto ou marca do prédio.
- **Fora da busca** (noindex, fora do sitemap) enquanto for exemplo.
- **Quando vierem as informações reais:** mudam os textos no `scripts/dados/residencias.json` e as imagens em `assets/residencias/`,
  e `node scripts/montar/residencias_montar.mjs` monta tudo de novo. Aí saem o aviso e o noindex, por decisão do Jean.
- **Dados:** a página não pede nem guarda nada, não tem Google Analytics nem cookies, e não chama servidor nenhum.
