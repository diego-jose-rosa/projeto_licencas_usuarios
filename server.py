import os
import sqlite3
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import openpyxl
from openpyxl import Workbook

app = Flask(__name__, static_folder='.')
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "database.db")
EXCEL_NAME = os.path.join(BASE_DIR, "registros_licencas.xlsx")

def salvar_no_excel(usuario_id, dados, sistemas):
    try:
        if os.path.exists(EXCEL_NAME):
            try:
                wb = openpyxl.load_workbook(EXCEL_NAME)
                ws = wb.active
                # Forçar cabeçalho atualizado
                headers = ["ID Sistema", "Data/Hora", "Nome do Colaborador", "Matrícula", "Setor", "Solicitante", "Técnico", "Sistemas Criados"]
                for i, header in enumerate(headers, 1):
                    ws.cell(row=1, column=i).value = header
                    ws.cell(row=1, column=i).font = openpyxl.styles.Font(bold=True)
            except PermissionError:
                msg = "⚠️ A planilha Excel está aberta. Por favor, feche-a para que o sistema possa salvá-la."
                print(msg)
                return False, msg
        else:
            wb = Workbook()
            ws = wb.active
            ws.title = "Licenças Cadastradas"
            # Cabeçalhos
            headers = ["ID Sistema", "Data/Hora", "Nome do Colaborador", "Matrícula", "Setor", "Solicitante", "Técnico", "Sistemas Criados"]
            ws.append(headers)
            
            # Estilo básico para o cabeçalho
            for cell in ws[1]:
                cell.font = openpyxl.styles.Font(bold=True)

        # Preparar descrição dos sistemas
        desc_sistemas = ", ".join([s['nome'] for s in sistemas])
        
        # Adicionar linha de dados
        nova_linha = [
            usuario_id,
            datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            dados.get('nomeCompleto'),
            dados.get('matricula'),
            dados.get('setor', '-'),
            dados.get('solicitante'),
            dados.get('tecnico', '-'),
            desc_sistemas
        ]
        ws.append(nova_linha)
        
        # Ajustar largura das colunas (Opcional: reduzir custo se muitas linhas)
        if ws.max_row < 500: # Evita lentidão em planilhas gigantes
            for col in ws.columns:
                max_length = 0
                column = col[0].column_letter
                for cell in col:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except: pass
                ws.column_dimensions[column].width = max_length + 2

        try:
            wb.save(EXCEL_NAME)
            print(f"✅ Dados salvos no Excel ID {usuario_id}")
            return True, "Sucesso"
        except PermissionError:
            msg = "⚠️ Erro: Não foi possível salvar a planilha porque ela está aberta no Excel. Feche-a e tente novamente."
            print(msg)
            return False, msg

    except Exception as e:
        msg = f"⚠️ Erro ao salvar no Excel: {e}"
        print(msg)
        return False, msg

def deletar_do_excel(usuario_id):
    try:
        if not os.path.exists(EXCEL_NAME):
            return True, "Planilha não existe"

        try:
            wb = openpyxl.load_workbook(EXCEL_NAME)
            ws = wb.active
        except PermissionError:
            return False, "⚠️ A planilha está aberta. Feche-a para permitir a exclusão."

        id_encontrado_count = 0
        id_procurado = str(usuario_id)
        
        # Itera de baixo para cima para não quebrar o índice ao deletar
        for row in range(ws.max_row, 1, -1):
            val = ws.cell(row=row, column=1).value
            if val is not None and str(val).strip() == id_procurado:
                ws.delete_rows(row)
                id_encontrado_count += 1
        
        if id_encontrado_count > 0:
            try:
                wb.save(EXCEL_NAME)
                print(f"🗑️ Sucesso: {id_encontrado_count} registro(s) removido(s) do Excel.")
                return True, "Sucesso"
            except PermissionError:
                return False, "⚠️ Erro ao salvar exclusão: A planilha está aberta."
        else:
            return True, "ID não encontrado no Excel (pode já ter sido removido ou nunca adicionado)"
            
    except Exception as e:
        print(f"⚠️ Erro ao deletar do Excel: {e}")
        return False, str(e)



def get_db_connection():

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    # Tabela de Licenças/Usuários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_completo TEXT NOT NULL,
            matricula TEXT NOT NULL,
            setor TEXT,
            solicitante TEXT NOT NULL,
            tecnico TEXT,
            data_cadastro DATETIME DEFAULT (datetime('now', 'localtime')),
            status TEXT DEFAULT 'Ativo'
        )
    ''')
    # Tabela de Sistemas Individuais
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sistemas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            sistema_nome TEXT NOT NULL,
            login TEXT,
            senha TEXT,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    conn.commit()
    conn.close()

# --- Rotas da API ---

@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    try:
        dados = request.json
        print(f"📥 Recebido via POST: {dados}")
        nome = dados.get('nomeCompleto')
        matricula = dados.get('matricula')
        setor = dados.get('setor')
        solicitante = dados.get('solicitante')
        tecnico = dados.get('tecnico')
        sistemas = dados.get('sistemas', []) 

        if not nome or not matricula or not solicitante:
            print("⚠️ Erro: Campos obrigatórios faltando.")
            return jsonify({"erro": "Campos obrigatórios faltando"}), 400

        conn = get_db_connection()
        cursor = conn.cursor()
        
        data_local = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Inserir usuário
        cursor.execute('''
            INSERT INTO usuarios (nome_completo, matricula, setor, solicitante, tecnico, data_cadastro)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (nome, matricula, setor, solicitante, tecnico, data_local))
        
        usuario_id = cursor.lastrowid
        print(f"✅ Usuário ID {usuario_id} salvo no Banco (Técnico: {tecnico})")

        # Inserir sistemas
        for sis in sistemas:
            if sis.get('login') or sis.get('senha'):
                cursor.execute('''
                    INSERT INTO sistemas (usuario_id, sistema_nome, login, senha)
                    VALUES (?, ?, ?, ?)
                ''', (usuario_id, sis['nome'], sis.get('login'), sis.get('senha')))

        conn.commit()
        conn.close()

        # Chamada para salvar no Excel
        excel_ok, excel_msg = salvar_no_excel(usuario_id, dados, sistemas)

        return jsonify({
            "sucesso": True, 
            "id": usuario_id,
            "excel_status": excel_ok,
            "excel_msg": excel_msg
        }), 201



    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/usuarios', methods=['GET'])
def listar_usuarios():
    try:
        conn = get_db_connection()
        usuarios = conn.execute('SELECT * FROM usuarios ORDER BY data_cadastro DESC').fetchall()
        
        resultado = []
        for u in usuarios:
            user_data = dict(u)
            sistemas = conn.execute('SELECT * FROM sistemas WHERE usuario_id = ?', (u['id'],)).fetchall()
            user_data['sistemas'] = [dict(s) for s in sistemas]
            resultado.append(user_data)
            
        conn.close()
        return jsonify(resultado)
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/usuarios/<int:id>/revogar', methods=['PATCH'])
def revogar_usuario(id):
    try:
        conn = get_db_connection()
        conn.execute('UPDATE usuarios SET status = "Revogado" WHERE id = ?', (id,))
        conn.commit()
        conn.close()
        return jsonify({"sucesso": True})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/usuarios/<int:id>', methods=['DELETE'])
def deletar_usuario(id):
    try:
        conn = get_db_connection()
        # Primeiro deletamos os sistemas vinculados ao usuário
        conn.execute('DELETE FROM sistemas WHERE usuario_id = ?', (id,))
        # Depois deletamos o usuário
        conn.execute('DELETE FROM usuarios WHERE id = ?', (id,))
        conn.commit()
        conn.close()

        # Sincronização com Excel
        excel_ok, excel_msg = deletar_do_excel(id)

        return jsonify({
            "sucesso": True,
            "excel_status": excel_ok,
            "excel_msg": excel_msg
        })

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


import time
import threading

# Controle de encerramento automático (Heartbeat)
ultima_atividade = time.time()
server_iniciado_em = time.time()

@app.route('/api/heartbeat', methods=['POST'])
def heartbeat():
    global ultima_atividade
    ultima_atividade = time.time()
    return jsonify({"status": "ok"})

def monitorar_atividade():
    """Verifica periodicamente se o servidor deve continuar rodando."""
    while True:
        time.sleep(2)
        agora = time.time()
        segundos_sem_sinal = agora - ultima_atividade
        tempo_vida_total = agora - server_iniciado_em
        
        # Carência de 10 segundos após iniciar antes de começar a matar por falta de sinal
        if tempo_vida_total < 10:
            continue

            
        # Se passarem mais de 15 segundos sem sinal das abas, fecha o servidor
        if segundos_sem_sinal > 15:
            print(f"\n[INFO] {int(segundos_sem_sinal)}s sem detectação de abas abertas.")
            print("🛑 Encerrando servidor automaticamente...")
            os._exit(0)

# --- Servir Frontend ---



@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    init_db()
    
    # Inicia a thread de monitoramento de inatividade
    threading.Thread(target=monitorar_atividade, daemon=True).start()
    
    print("\n" + "="*50)
    print("🚀 SERVIDOR VIEMAR V2 INICIADO")
    print("🔗 Acesse em: http://localhost:3000")
    print("💡 O servidor fechará automaticamente ao fechar todas as abas.")
    print("="*50 + "\n")
    
    app.run(host='0.0.0.0', port=3000, debug=False)

