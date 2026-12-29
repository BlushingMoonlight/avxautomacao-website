/* As cenas da sala nas páginas das residências (DEC-275): cada botão muda as duas camadas de luz da imagem, com a transição do
   residencias.css. Sem JavaScript, a sala aparece acesa, e os botões não aparecem. Nada vai ao Google Analytics. */
(function () {
  var sala = document.querySelector('[data-sala]'), cenas = document.querySelector('.res-cenas'), diz = document.querySelector('.res-diz');
  if (!sala || !cenas) return;
  var botoes = [].slice.call(cenas.querySelectorAll('button'));
  function ligar(b) {
    botoes.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    sala.style.setProperty('--luz', b.dataset.luz / 100); sala.style.setProperty('--cena', b.dataset.cena / 100);
    diz.textContent = b.dataset.diz;
  }
  botoes.forEach(function (b) { b.addEventListener('click', function () { ligar(b); }); });
  cenas.hidden = diz.hidden = false;
})();
