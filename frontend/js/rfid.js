async function scan() {
    let uid = document.getElementById("uid").value;
    let pin = document.getElementById("pin").value;

    let r = await apiPost("/turnos/scan", {uid, pin});

    msg.innerHTML = "<div class='ok'>" + JSON.stringify(r) + "</div>";
}
