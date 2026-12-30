// Função para alternar o status
function toggleStatus(button) {
    const id = button.getAttribute('data-id');
    const currentStatus = button.textContent.trim();
    const newStatus = currentStatus === 'Pendente' ? 'Aceito' : 'Pendente';

    fetch('/admin/update_status', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: parseInt(id), status: newStatus })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            button.textContent = newStatus;
            button.className = 'status-btn ' + newStatus.toLowerCase();
        } else {
            console.error('Erro ao atualizar status:', data.error);
        }
    })
    .catch(error => console.error('Erro na requisição:', error));
}

// Função para remover o produto
function removeDonation(button) {
    const id = button.getAttribute('data-id');
    const row = button.closest('tr');
    const statusCell = row.querySelector('.status-btn');
    const status = statusCell ? statusCell.textContent.trim() : '';

    if (status === 'Pendente') {
        alert('Não é possível remover produtos com status Pendente.');
        return;
    }

    if (confirm('Tem certeza que deseja remover este produto?')) {
        fetch('/admin/remove_donation', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: parseInt(id) })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                button.closest('tr').remove();
            } else {
                alert('Erro ao remover produto: ' + data.error);
            }
        })
        .catch(error => console.error('Erro na requisição:', error));
    }
}
