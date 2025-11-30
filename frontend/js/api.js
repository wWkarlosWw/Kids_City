const API = "http://localhost:8000";

async function apiPost(url, body) {
    const res = await fetch(API + url, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    return res.json();
}

async function apiGet(url) {
    const res = await fetch(API + url);
    return res.json();
}
