const API_URL = "http://192.168.4.2:8000"; 
async function login() {
const u = document.getElementById("user").value;
const p = document.getElementById("pass").value;

// Login admin — Usuario: admin / Pass: 1234
if (u === "admin") {
    if (p === "1234") {
        localStorage.setItem("tipo", "admin");
        localStorage.setItem("nombre", "Administrador");
        window.location = "dashboard.html";
        return;
    } else {
        document.getElementById("msg").innerHTML =
            "<div class='error'>Contraseña incorrecta</div>";
        return;
    }
}

// Login usuairos
try {
    const res = await fetch(`${API_URL}/usuarios/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pin: p })
    });

    if (!res.ok) {
        document.getElementById("msg").innerHTML =
            "<div class='error'>CI incorrecto</div>";
        return;
    }

    const data = await res.json();

    localStorage.setItem("tipo", "usuario");
    localStorage.setItem("id_usuario", data.usuario.id);
    localStorage.setItem("nombre", data.usuario.nombre);

    window.location = "dashboard_usuario.html";
}
catch (error) {
    console.log(error);
    document.getElementById("msg").innerHTML =
        "<div class='error'>Error de comunicación con el servidor</div>";
}

}

function verificarLogin() {
if (!localStorage.getItem("tipo")) {
window.location = "index.html";
}
}

function logout() {
localStorage.clear();
window.location = "index.html";
}
