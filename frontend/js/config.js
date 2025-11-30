async function savePrecio() {
    let precio_minuto = document.getElementById("precio").value;
    let r = await apiPost("/config/precio", {precio_minuto});
    msg.innerHTML = "<div class='ok'>Precio actualizado</div>";
}
