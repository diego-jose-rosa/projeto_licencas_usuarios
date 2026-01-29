document.addEventListener('DOMContentLoaded', () => {
    const themeBtn = document.getElementById('theme-btn');
    const html = document.documentElement;
    const form = document.getElementById('license-form');

    // --- Theme Logic ---
    const savedTheme = localStorage.getItem('theme') || 'light';
    html.setAttribute('data-theme', savedTheme);

    themeBtn.addEventListener('click', () => {
        const currentTheme = html.getAttribute('data-theme');
        const newTheme = currentTheme === 'light' ? 'dark' : 'light';
        html.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
    });

    // --- Form Logic ---
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            // 1. Coletar dados
            const nome = document.getElementById('nome').value;
            const matricula = document.getElementById('matricula').value;
            const setor = document.getElementById('setor').value;
            const solicitante = document.getElementById('solicitante').value;
            const tecnico = document.getElementById('tecnico').value;

            const sistemasInput = document.querySelectorAll('[data-system]');
            const sistemasMap = {};

            sistemasInput.forEach(input => {
                const sysName = input.getAttribute('data-system');
                const field = input.getAttribute('data-field');
                if (!sistemasMap[sysName]) sistemasMap[sysName] = { nome: sysName };
                sistemasMap[sysName][field] = input.value;
            });

            const sistemasFinal = Object.values(sistemasMap).filter(s => s.login || s.senha);

            const payload = {
                nomeCompleto: nome,
                matricula: matricula,
                setor: setor,
                solicitante: solicitante,
                tecnico: tecnico,
                sistemas: sistemasFinal
            };

            // 2. Salvar no Banco de Dados (API Python)
            try {
                const response = await fetch('/api/usuarios', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });

                if (response.ok) {
                    const result = await response.json();
                    console.log('Dados salvos no SQLite!', result);

                    if (result.excel_status) {
                        alert('✅ Usuário cadastrado com sucesso!');
                    } else {
                        alert('✅ Usuário salvo no banco de dados,\n\n' + result.excel_msg);
                    }
                } else {
                    const errorData = await response.json();
                    alert('❌ Erro no Servidor: ' + (errorData.erro || 'Erro desconhecido'));
                }
            } catch (err) {
                console.error('Erro de conexão:', err);
                alert('⚠️ Erro de Conexão: O navegador não conseguiu falar com o Python.\n\nDetalhe: ' + err.message + '\n\nCertifique-se que o terminal está rodando o server.py corretamente.');
            }

            // 3. Gerar PDF
            gerarPDF(nome, matricula, setor, sistemasFinal);
        });
    }
});
