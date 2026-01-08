// scripts personalizados do projeto tarefas

// exibe mensagem no console quando a pagina carrega
document.addEventListener('DOMContentLoaded', function() {
   console.log('Projeto Tarefas carregado com sucesso!');
   
   // adiciona animacao aos cards com delay progressivo
   const cards = document.querySelectorAll('.card-animado');
   cards.forEach(function(card, index) {
      card.style.animationDelay = (index * 0.1) + 's';
   });
});