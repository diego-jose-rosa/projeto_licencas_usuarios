function gerarPDF(nome, matricula, setor, sistemas) {
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();

    // Estilos do PDF
    const blue = [14, 165, 233];
    const gray = [100, 116, 139];

    // Cabeçalho - Mais compacto
    doc.setFillColor(248, 250, 252);
    doc.rect(0, 0, 210, 30, 'F');

    doc.setTextColor(15, 23, 42);
    doc.setFontSize(18);
    doc.setFont("helvetica", "bold");
    doc.text("Guia de Acessos TI", 20, 20);

    doc.setFontSize(9);
    doc.setFont("helvetica", "normal");
    doc.setTextColor(...gray);
    doc.text(`Gerado em: ${new Date().toLocaleDateString('pt-BR')} ${new Date().toLocaleTimeString('pt-BR')}`, 190, 20, { align: 'right' });

    // Dados do Usuário - Em Linha Única
    let y = 42;
    doc.setTextColor(...blue);
    doc.setFontSize(11);
    doc.setFont("helvetica", "bold");
    doc.text("INFORMAÇÕES DO COLABORADOR", 20, y);

    y += 7;
    doc.setTextColor(0);
    doc.setFontSize(10);
    doc.setFont("helvetica", "normal");
    doc.text(`Nome: ${nome}`, 20, y);
    doc.text(`Matrícula: ${matricula}`, 105, y);
    doc.text(`Setor: ${setor || 'Não informado'}`, 155, y);

    // Sistemas - Título menor
    y += 12;
    doc.setTextColor(...blue);
    doc.setFontSize(11);
    doc.setFont("helvetica", "bold");
    doc.text("CREDENCIAS DE SISTEMAS", 20, y);

    y += 4;
    sistemas.forEach(sis => {
        // Normalizar dados do banco (sistema_nome -> nome)
        const sNome = sis.nome || sis.sistema_nome;

        y += 8;
        doc.setFillColor(241, 245, 249);
        const blockHeight = sis.senha ? 16 : 9;
        doc.roundedRect(20, y, 170, blockHeight, 1.5, 1.5, 'F');

        doc.setTextColor(15, 23, 42);
        doc.setFontSize(10);
        doc.setFont("helvetica", "bold");
        doc.text(sNome, 25, y + 6);

        doc.setFont("helvetica", "normal");
        doc.text(`Usuário: ${sis.login || '-'}`, 75, y + 6);

        if (sis.senha) {
            doc.setFont("helvetica", "bold");
            doc.text(`Senha:`, 75, y + 12);
            doc.setFont("helvetica", "normal");
            doc.text(sis.senha, 90, y + 12);
        }

        y += blockHeight - 2;
    });

    // Observações Finais
    y += 12;
    doc.setFontSize(8.5);
    doc.setFont("helvetica", "bold");
    doc.setTextColor(...gray);

    const obs1 = "OBS 1: O login do BI se dá com o mesmo usuário e senha da REDE, inclusive se a senha for redefinida em alguma ocasião.";
    const obs2 = "OBS 2: O login do TEAMS se dá com o mesmo usuário e senha do EMAIL, inclusive se a senha for redefinida em alguma ocasião.";

    doc.text(obs1, 20, y);
    doc.text(obs2, 20, y + 4.5);

    // Rodapé
    doc.setFontSize(8);
    doc.setFont("helvetica", "normal");
    const nota = "Nota: Por motivos de segurança, altere suas senhas temporárias no primeiro acesso.";
    doc.text(nota, 105, 285, { align: 'center' });

    window.open(doc.output('bloburl'), '_blank');
}
