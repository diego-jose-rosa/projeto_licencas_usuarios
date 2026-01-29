/**
 * Sistema de Heartbeat para fechar o servidor automaticamente
 */
(function iniciarHeartbeat() {
    // Detecta se estamos rodando no localhost ou num arquivo local
    const serverUrl = window.location.origin.includes('http')
        ? ''
        : 'http://localhost:3000';

    console.log("💓 Heartbeat iniciado. Servidor alvo:", serverUrl || "Origem atual");

    function enviarSinal() {
        fetch(serverUrl + '/api/heartbeat', {
            method: 'POST',
            mode: 'cors', // Garante funcionamento se aberto via file://
            cache: 'no-store',
            body: JSON.stringify({ timestamp: Date.now() }),
            headers: { 'Content-Type': 'application/json' }
        }).catch(err => {
            // Se falhar, tentamos o endereço padrão caso o origin esteja vago
            if (!serverUrl) {
                fetch('http://localhost:3000/api/heartbeat', {
                    method: 'POST',
                    mode: 'cors',
                    body: JSON.stringify({ retry: true }),
                    headers: { 'Content-Type': 'application/json' }
                }).catch(() => { });
            }
        });
    }

    // Sinal imediato e a cada 5 segundos
    enviarSinal();
    setInterval(enviarSinal, 5000);
})();

