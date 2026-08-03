async function register(){
    console.log("try to register")
    const login = document.getElementById("login").textContent
    const password = document.getElementById("password").textContent
    const response = await fetch(`/reg?login=${login}`, {method: "POST"});
    const data = await response.json()
    document.getElementById("clickss").textContent = data.clicks;
}