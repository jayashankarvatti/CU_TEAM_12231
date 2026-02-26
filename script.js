function logout() {
    window.location.href = "login.html";
}

async function predict() {
    let age = document.getElementById("age").value;
    let bp = document.getElementById("bp").value;
    let weight = document.getElementById("weight").value;

    let response = await fetch(`http://127.0.0.1:8000/predict?mother_age=${age}&bp=${bp}&baby_weight=${weight}`);
    let data = await response.json();

    document.getElementById("result").innerText = "Risk: " + data.prediction;

    let riskValue = data.prediction === "High Risk" ? 80 : 30;

    new Chart(document.getElementById("riskChart"), {
        type: 'bar',
        data: {
            labels: ["Risk Level"],
            datasets: [{
                label: "Risk %",
                data: [riskValue],
                backgroundColor: "#3498db"
            }]
        }
    });
}

async function vaccine() {
    let dob = document.getElementById("dob").value;

    let response = await fetch(`http://127.0.0.1:8000/vaccine-reminder?dob=${dob}`);
    let data = await response.json();

    let list = document.getElementById("vaccines");
    list.innerHTML = "";

    data.forEach(v => {
        let li = document.createElement("li");
        li.innerText = `${v.vaccine} - ${v.due_date}`;
        list.appendChild(li);
    });
}