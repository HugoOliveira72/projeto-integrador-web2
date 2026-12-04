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
const botaoAtualizar = document.getElementById("atualizar-lista");
const listaEventos = document.getElementById("lista-eventos");
const contagemEventos = document.getElementById("contagem-eventos");

function criarItemEvento(evento) {
    const li = document.createElement("li");

    const idStrong = document.createElement("strong");
    idStrong.textContent = evento.id;

    const vagasTexto = evento.vagas === null || evento.vagas === undefined ? "" : evento.vagas;
    const localTexto = evento.local || "";

    const infoNode = document.createTextNode(
        ` — ${evento.nome} — ${evento.data} — ${localTexto} — ${vagasTexto} vagas `
    );

    const linkEditar = document.createElement("a");
    linkEditar.href = `/editar/${evento.id}`;
    linkEditar.className = "btn";
    linkEditar.textContent = "Editar";

    const formExcluir = document.createElement("form");
    formExcluir.method = "post";
    formExcluir.action = `/deletar/${evento.id}`;
    formExcluir.onsubmit = function () {
        return confirm("Excluir este evento?");
    };

    const btnExcluir = document.createElement("button");
    btnExcluir.type = "submit";
    btnExcluir.textContent = "Excluir";

    formExcluir.appendChild(btnExcluir);
    li.append(idStrong, infoNode, linkEditar, " ", formExcluir);

    return li;
}

async function atualizarListaEventos() {
    console.log("[DEBUG] Clique em atualizar-lista", { botaoAtualizar, listaEventos, contagemEventos });

    if (!botaoAtualizar || !listaEventos) {
        console.warn("[DEBUG] Elementos #atualizar-lista ou #lista-eventos não encontrados no DOM.");
        return;
    }

    const textoOriginal = botaoAtualizar.textContent;
    botaoAtualizar.disabled = true;
    botaoAtualizar.textContent = "Atualizando...";

    try {
        const resposta = await fetch("/api/eventos", {
            headers: { "Accept": "application/json" }
        });

        console.log("[DEBUG] Resposta /api/eventos:", resposta.status);

        if (resposta.status === 401) {
            window.location.href = "/login";
            return;
        }

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`);
        }

        const eventos = await resposta.json();
        console.log("[DEBUG] Eventos recebidos:", eventos);

        listaEventos.innerHTML = "";

        if (contagemEventos) {
            contagemEventos.textContent = eventos.length > 0
                ? `${eventos.length} evento(s) cadastrados.`
                : "Nenhum evento cadastrado.";
        }

        eventos.forEach((evento) => {
            listaEventos.appendChild(criarItemEvento(evento));
        });
    } catch (erro) {
        console.error("[DEBUG] Erro ao atualizar lista de eventos:", erro);
        if (contagemEventos) {
            contagemEventos.textContent = "Não foi possível atualizar a lista agora.";
        }
    } finally {
        botaoAtualizar.disabled = false;
        botaoAtualizar.textContent = textoOriginal;
    }
}

if (botaoAtualizar) {
    botaoAtualizar.addEventListener("click", atualizarListaEventos);
}

// Reagir a um submit do formulário de login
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
