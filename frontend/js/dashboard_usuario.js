const API = "http://192.168.4.2:8000";

let user_id = null;
let entrada_timestamp = null; 
let pausa_fin = null;
let temporizador_interval = null;

//logincito
if (!localStorage.getItem("id_usuario")) {
    window.location = "index.html"; 
} else {
    user_id = localStorage.getItem("id_usuario");
}

document.getElementById("nombre_user").innerText = "Usuario #" + user_id;


async function cargarEstado() {
    const res = await fetch(API + "/usuarios/" + user_id);
    const data = await res.json();

    document.getElementById("saldo").innerText = data.saldo + " Bs";

    entrada_timestamp = data.entrada_timestamp ? new Date(data.entrada_timestamp) : null;
    pausa_fin = data.pausa_fin ? new Date(data.pausa_fin) : null;

    iniciarTemporizador();
}

cargarEstado();


// temporizador (arreglar)
function iniciarTemporizador() {
    if (temporizador_interval) clearInterval(temporizador_interval);

    temporizador_interval = setInterval(() => {
        if (!entrada_timestamp) {
            document.getElementById("timer").innerText = "00:00:00";
            return;
        }

        let ahora = new Date();

        // Si está en pausa
        if (pausa_fin && ahora < pausa_fin) {
            document.getElementById("timer").innerText = "PAUSADO";
            return;
        }

        // Tiempo
        let diff = Math.floor((ahora - entrada_timestamp) / 1000);

        let h = String(Math.floor(diff / 3600)).padStart(2, '0');
        let m = String(Math.floor((diff % 3600) / 60)).padStart(2, '0');
        let s = String(diff % 60).padStart(2, '0');

        document.getElementById("timer").innerText = `${h}:${m}:${s}`;
    }, 1000);
}


// Pausa para recoger
async function recoger() {
    const res = await fetch(API + "/usuario/pausar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: user_id })
    });

    const data = await res.json();

    if (data.ok) {
        document.getElementById("msg").innerText = "Temporizador pausado por 5 minutos.";
        pausa_fin = new Date(data.pausa_fin);
    } else {
        document.getElementById("msg").innerText = data.error;
    }
}
