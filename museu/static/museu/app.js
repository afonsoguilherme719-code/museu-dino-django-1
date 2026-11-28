document.addEventListener('DOMContentLoaded', () => {
    const botao = document.querySelector('#botao-curiosidade');
    const texto = document.querySelector('#curiosidade-texto');

    if (botao && texto) {
        botao.addEventListener('click', () => {
            texto.classList.toggle('escondido');
            if (texto.classList.contains('escondido')) {
                botao.textContent = 'Mostrar detalhes';
            } else {
                botao.textContent = 'Esconder detalhes';
            }
        });
    }

    const btnQuiz = document.querySelector('#btn-quiz-maior');
    const selectRival = document.querySelector('#rival-select');
    const resultadoQuiz = document.querySelector('#resultado-quiz');

    if (btnQuiz && selectRival && resultadoQuiz) {
        btnQuiz.addEventListener('click', () => {
            const nomeAtual = btnQuiz.dataset.atualNome;
            const tamAtual = parseFloat(btnQuiz.dataset.atualTamanho);

            const opcaoSelecionada = selectRival.options[selectRival.selectedIndex];
            const nomeRival = opcaoSelecionada.dataset.nome;
            const tamRival = parseFloat(opcaoSelecionada.value);

            if (tamAtual > tamRival) {
                const diff = (tamAtual - tamRival).toFixed(1);
                resultadoQuiz.textContent = `🏆 ${nomeAtual} (${tamAtual} m) é maior que ${nomeRival} (${tamRival} m) por ${diff} m!`;
            } else if (tamRival > tamAtual) {
                const diff = (tamRival - tamAtual).toFixed(1);
                resultadoQuiz.textContent = `🏆 ${nomeRival} (${tamRival} m) é maior que ${nomeAtual} (${tamAtual} m) por ${diff} m!`;
            } else {
                resultadoQuiz.textContent = `🤝 Empate! ${nomeAtual} e ${nomeRival} têm o mesmo tamanho (${tamAtual} m).`;
            }
        });
    }
});