// Função para atualizar produtos automaticamente via polling
function atualizarProdutos() {
    fetch('/produtos_json')
        .then(response => response.json())
        .then(produtos => {
            const container = document.querySelector('.row.justify-content-center.g-4');
            if (!container) return;

            // Limpar produtos existentes
            container.innerHTML = '';

            if (produtos.length === 0) {
                container.innerHTML = '<h1 style="text-align: center; color: white;">Nenhum produto cadastrado!</h1>';
                return;
            }

            produtos.forEach(produto => {
                const produtoHTML = `
                    <div class="col-sm-6 col-md-3">
                        <div class="card shadow-sm card-custom-style">
                            <img src="/static/img/${produto.imagem}" class="card-img-top card-img-custom" alt="...">
                            <div class="card-body-custom">
                                <br>
                                <h5 class="card-section-title">${produto.nome}</h5>
                                <hr>

                                <div class="card-details-grid">
                                    <div class="detail-item">
                                        <i class="bi bi-box-seam-fill icon-detail"></i>
                                        <span class="detail-label">Categoria</span>
                                        <span class="detail-value"><b> ${produto.categorias} </b></span>
                                    </div>

                                    <div class="detail-item detail-item-right">
                                        <i class="bi bi-palette-fill icon-detail"></i>
                                        <span class="detail-label">Cor</span>
                                        <span class="detail-value"><b> ${produto.cor} </b></span>
                                    </div>

                                    <div class="detail-item">
                                        <i class="bi bi-arrows-fullscreen icon-detail"></i>
                                        <span class="detail-label">Tamanho</span>
                                        <span class="detail-value"><b> ${produto.tamanho} </b></span>
                                    </div>

                                    <div class="detail-item detail-item-right">
                                        <i class="bi bi-award-fill icon-detail"></i>
                                        <span class="detail-label">Marca</span>
                                        <span class="detail-value"><b> ${produto.marca} </b></span>
                                    </div>
                                </div>

                                <hr>
                                <h5 class="card-section-title description-title">Descrição</h5>
                                <p class="card-text-custom"> ${produto.descricao} </p>
                                <br>

                                <a href="/obter_produto/${produto.id}"
                                onclick="return alert('O produto aparecerá no Produtos Obtidos após liberação.');"
                                class="btn-obter d-block mx-auto" style="margin-bottom: 0.5rem; display:block; text-align:center;">
                                Obter
                                </a>
                                <a href="/adicionar_meusInteresses/${produto.id}">
                                    <span class="sacola-circle" style="position: absolute; right: 1rem; top: 95%; transform: translateY(-50%); color: #38bd55 !important; border: none !important;">
                                        <i class="bi bi-bag-plus-fill" style="font-size: 2.3rem !important;"></i>
                                    </span>
                                </a>
                            </div>
                        </div>
                    </div>
                `;
                container.insertAdjacentHTML('beforeend', produtoHTML);
            });
        })
        .catch(error => console.error('Erro ao atualizar produtos:', error));
}

// Iniciar polling a cada 5 segundos
setInterval(atualizarProdutos, 5000);
