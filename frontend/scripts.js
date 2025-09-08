document.addEventListener('DOMContentLoaded', function() {
    const statusBox = document.getElementById("status-modal"); // corrigido
    const statusTitle = document.getElementById("status-title");
    const statusText = document.getElementById("status-text");
    const closeButton = document.getElementsByClassName("close-button")[0];

    let statusInterval;

    document.getElementById('finalizar-compra').addEventListener('click', function() {
        // Exibe modal
        statusTitle.innerText = "Aguardando Confirmação";
        statusText.innerText = "Sua compra está sendo processada. Aguarde a confirmação.";
        statusBox.style.display = "flex"; // para centralizar corretamente

        fetch('http://localhost:4566/2015-03-31/functions/purchaseSimulation/invocations', {
            method: 'POST',
            body: JSON.stringify({}) // necessário enviar corpo vazio
        })
        .then(response => response.ok ? response.json() : Promise.reject('Erro: ' + response.status))
        .then(data => {
            console.log("Compra simulada:", data);

            // Começa a checar o status a cada 3 segundos
            statusInterval = setInterval(checkStatus, 3000);
        })
        .catch(error => console.error('Erro ao simular a compra:', error));
    });

    // Fecha o modal ao clicar no X
    closeButton.addEventListener('click', () => {
        statusBox.style.display = "none";
        clearInterval(statusInterval);
    });

    // Fecha modal ao clicar fora do conteúdo
    window.onclick = function(event) {
        if (event.target == statusBox) {
            statusBox.style.display = "none";
            clearInterval(statusInterval);
        }
    };

    function checkStatus() {
        fetch('http://localhost:4566/2015-03-31/functions/checkPurchaseStatus/invocations', {
            method: 'POST',
            body: JSON.stringify({})
        })
        .then(response => response.ok ? response.json() : Promise.reject('Erro: ' + response.status))
        .then(data => {
            console.log("Status recebido:", data);
            if (data?.body) {
                const responseData = JSON.parse(data.body);
                if (responseData.purchase_status) {
                    statusTitle.innerText = "Status da Compra";
                    statusText.innerText = responseData.purchase_status;

                    if (responseData.purchase_status === "Compra Efetuada") {
                        // Fecha modal após 5 segundos
                        clearInterval(statusInterval);
                        setTimeout(() => { statusBox.style.display = "none"; }, 5000);
                    }
                }
            }
        })
        .catch(error => console.error('Erro ao verificar status:', error));
    }
});
