async function vincular() {
    let id_usuario = document.getElementById("u_id").value;
    let uid = document.getElementById("uid").value;

    let r = await apiPost("/tarjetas/vincular", {id_usuario, uid});

    if (r.status === "ok") {
        msg.innerHTML = "<div class='ok'>Tarjeta vinculada</div>";
    }
}
