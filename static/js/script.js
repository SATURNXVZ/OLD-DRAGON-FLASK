// Funções JavaScript para interatividade
document.addEventListener('DOMContentLoaded', function() {
    console.log('Sistema de Criação de Personagens carregado!');
    
    // Efeitos de hover para cards
    const cards = document.querySelectorAll('.mode-card, .info-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.boxShadow = '0 10px 20px rgba(0,0,0,0.2)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = 'none';
        });
    });
    
    // Função para mostrar erro
function mostrarErro(mensagem) {
    const errorDiv = document.getElementById('error-message');
    const errorText = document.getElementById('error-text');
    
    errorText.textContent = mensagem;
    errorDiv.style.display = 'block';
    
    // Esconder após 5 segundos
    setTimeout(() => {
        errorDiv.style.display = 'none';
    }, 5000);
}

// Função para verificar duplicatas em tempo real
function verificarDuplicatas() {
    const valores = Array.from(selects).map(s => s.value).filter(Boolean);
    const duplicatas = valores.filter((item, index) => valores.indexOf(item) !== index);
    
    if (duplicatas.length > 0) {
        mostrarErro(`Valor duplicado: ${duplicatas[0]}. Use cada valor apenas uma vez!`);
        return true;
    }
    
    document.getElementById('error-message').style.display = 'none';
    return false;
}

// Adicionar verificação em tempo real
selects.forEach(select => {
    select.addEventListener('change', function() {
        atualizarOpcoes();
        verificarDuplicatas();
    });
});

    // Validação de formulário
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = this.querySelectorAll('input[required], select[required]');
            let valid = true;
            
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    valid = false;
                    input.style.borderColor = 'red';
                } else {
                    input.style.borderColor = '';
                }
            });
            
            if (!valid) {
                e.preventDefault();
                alert('Por favor, preencha todos os campos obrigatórios!');
            }
        });
    });
});