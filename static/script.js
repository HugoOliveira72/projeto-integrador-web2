// Função do botão alternar exibição

var botao = document.getElementById("alternar");

if (botao) {
    botao.addEventListener("click", alternarExibicao); {
        console.log("Usuario clicou no botão");
        document.body.classList.toggle("modo-escuro");
    }
}

function alternarExibicao() {
    botao.style.backgroundColor = "red";
    botao.style.color = "white";
    botao.textContent = "Exibição alternada!";
}

// Parte do FETCH

// Reagir a um submit do formulário

var formLogin = document.getElementById("formLogin");
const error = document.getElementById("error");

if (formLogin && error) {
    formLogin.addEventListener("submit", function fazerLogin(evento) {
        //Guarda o valor do input senha
        var senha = document.getElementById("senha").value;
        let mensagemErro = "";

        //Tamanho min da senha eh 6 e max 20
        if(senha.length < 6) {
            mensagemErro = "A senha deve ter pelo menos 6 caracteres.";
        } else if (senha.length > 20) {
            mensagemErro = "A senha não pode ter mais de 20 caracteres.";
        }

        error.textContent = mensagemErro;
        // temos que criar esse evento
        if (mensagemErro) {
            evento.preventDefault();
        }

    });
}
