async function crearUsuario() {
const nombre = document.getElementById("nombre").value;
const pin = document.getElementById("pin").value;

if (!nombre || !pin) {
    document.getElementById("res").innerHTML =
        "<div class='error'>Completa todos los campos</div>";
    return;
}

const r = await apiPost("/usuarios/crear", { nombre, pin });

if (r.status === "ok") {
    document.getElementById("res").innerHTML =
        "<div class='ok'>Usuario creado ID: " + r.id_usuario + "</div>";
    listarUsuarios();
} else {
    document.getElementById("res").innerHTML =
        "<div class='error'>No se pudo crear el usuario</div>";
}

}

async function listarUsuarios() {
const r = await apiGet("/usuarios/listar");
const div = document.getElementById("listar");
div.innerHTML = "";

r.usuarios.forEach(u => {
    div.innerHTML += `
        <div class="item">
            <b>${u.nombre}</b> — CI: ${u.ci} — Registrado: ${u.fecha_registro}
        </div>
    `;
});

}
listarUsuarios();

async function buscarUsuario() {
const q = document.getElementById("buscar").value;

if (q.length < 1) {
    listarUsuarios();
    return;
}

const r = await apiGet(`/usuarios/buscar?query=${q}`);

const div = document.getElementById("resultados");
div.innerHTML = "";

r.resultados.forEach(u => {
    div.innerHTML += `
        <div class="item">
            <b>${u.nombre}</b> — CI: ${u.ci}
        </div>
    `;
});

}
