async function recargar() {
    let id_usuario = document.getElementById("id_u").value;
    let monto = document.getElementById("monto").value;

    let r = await apiPost("/recargas/agregar", {id_usuario, monto});

    document.getElementById("msg").innerHTML =
        "<div class='ok'>Recarga completada</div>";
}
