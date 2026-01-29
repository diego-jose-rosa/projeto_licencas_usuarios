# 📋 Gerenciador de Licenças - Viemar Automotive

Sistema moderno para gerenciamento de acessos e licenças de usuários, com persistência em banco de dados e geração automática de PDFs.

## 🚀 Funcionalidades

- ✅ **Cadastro de Novos Usuários**: Formulário intuitivo para registrar dados pessoais e credenciais de sistemas.
- ✅ **Histórico Centralizado**: Visualização de todos os usuários cadastrados com status (Ativo/Revogado).
- ✅ **Revogação de Acessos**: Possibilidade de revogar acessos diretamente pelo histórico.
- ✅ **Persistência de Dados**: Banco de dados SQLite para armazenamento seguro das informações.
- ✅ **Geração de PDF**: Guia de acessos profissional gerada via jsPDF.
- ✅ **Tema Dark/Light**: Interface moderna com suporte a modo escuro.

## 📁 Estrutura do Projeto

```
projeto_licencas_usuario/
│
├── index.html              # Página principal - Cadastro de usuários
├── historico.html          # Página de histórico e gerenciamento
├── server.py               # Servidor backend (Flask)
├── database.db             # Banco de dados SQLite
├── README.md               # Documentação do projeto
│
├── css/
│   └── main.css            # Estilos modernos da aplicação (CSS Variáveis + Glassmorphism)
│
├── js/
│   ├── app.js              # Lógica da página de cadastro e integração com API
│   └── pdf-util.js         # Utilitário para geração de PDFs
│
└── imagens/
    ├── logo.png            # Logo da Viemar
    └── favicon.ico         # Ícone do navegador
```

## ⚙️ Tecnologias Utilizadas

### Frontend
- **HTML5 / CSS3**: Layout responsivo com CSS Grid e Flexbox.
- **JavaScript (Vanilla)**: Manipulação dinâmica e comunicação assíncrona.
- **jsPDF**: Geração de documentos PDF no lado do cliente.
- **Google Fonts (Inter)**: Tipografia profissional.

### Backend
- **Python / Flask**: Servidor leve para gerenciar a API e servir arquivos estáticos.
- **SQLite**: Banco de dados relacional para persistência simples e eficiente.
- **Flask-CORS**: Suporte a requisições Cross-Origin.

## 🛠️ Como Iniciar

### Pré-requisitos
- Python 3.x instalado.
- Bibliotecas Flask e Flask-CORS:
  ```bash
  pip install flask flask-cors
  ```

### Executando o Sistema
1. Navegue até a pasta do projeto.
2. Execute o servidor:
   ```bash
   python server.py
   ```
3. Acesse no navegador: `http://localhost:3000`

---

## 👨‍💻 Desenvolvedor
**Diego José Rosa da Silva**  
Departamento de TI - Viemar Automotive  
2026

**© 2026 Viemar Automotive. Todos os direitos reservados.**
