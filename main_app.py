import os
import subprocess
import threading
import time
import sys
from server import app, init_db, monitorar_atividade

def run_server():
    init_db()
    
    # GARANTE que o monitor de inatividade inicie mesmo no modo nativo
    threading.Thread(target=monitorar_atividade, daemon=True).start()
    
    # Roda o Flask em modo silencioso
    app.run(host='127.0.0.1', port=3000, debug=False, use_reloader=False)


def launch_app():
    # Aguarda o servidor Flask iniciar
    time.sleep(2)
    
    # URL do sistema
    url = "http://localhost:3000"
    
    # Tenta abrir no Edge em "Modo App" (mais nativo no Windows)
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    
    if os.path.exists(edge_path):
        subprocess.Popen([edge_path, f"--app={url}"])
    elif os.path.exists(chrome_path):
        subprocess.Popen([chrome_path, f"--app={url}"])
    else:
        # Se nenhum browser for encontrado em caminhos padrão, usa o padrão do sistema
        import webbrowser
        webbrowser.open(url)

if __name__ == "__main__":
    print("🚀 Iniciando Gerenciador de Licenças em modo nativo...")
    
    # 1. Inicia o servidor em uma thread separada
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # 2. Lança a interface visual
    launch_app()
    
    # 3. Mantém o processo pai vivo enquanto a thread do servidor rodar
    # Como a thread é daemon, o script termina se a thread principal terminar.
    # Vamos esperar o usuário fechar o terminal ou dar Ctrl+C
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Encerrando sistema...")
        sys.exit(0)
