const API = "http://127.0.0.1:8000";

const token = localStorage.getItem("token");

if (!token) {

    window.location.href = "index.html";

}

// Logout

document.getElementById("logoutBtn").onclick = function () {

    localStorage.removeItem("token");

    window.location.href = "index.html";

};

// Load Existing Profile

async function loadProfile() {

    const response = await fetch(API + "/profile", {

        headers: {

            "Authorization": "Bearer " + token

        }

    });

    if (response.ok) {

        const data = await response.json();

        document.getElementById("patient_name").value = data.patient_name;

        document.getElementById("age").value = data.age;

        document.getElementById("gender").value = data.gender;

        document.getElementById("blood_group").value = data.blood_group;

        document.getElementById("mobile").value = data.mobile;

        document.getElementById("email").value = data.email;

    }

}

loadProfile();

document.getElementById("updateForm").addEventListener("submit", async function(e){

    e.preventDefault();

    const updatedData = {

        patient_name: document.getElementById("patient_name").value,

        age: Number(document.getElementById("age").value),

        gender: document.getElementById("gender").value,

        blood_group: document.getElementById("blood_group").value,

        mobile: document.getElementById("mobile").value,

        email: document.getElementById("email").value

    };

    const response = await fetch(API + "/update_profile",{

        method:"PUT",

        headers:{

            "Content-Type":"application/json",

            "Authorization":"Bearer " + token

        },

        body:JSON.stringify(updatedData)

    });

    const data = await response.json();

    if(response.ok){

        document.getElementById("message").style.color="green";

        document.getElementById("message").innerHTML=data.message;

    }

    else{

        document.getElementById("message").style.color="red";

        document.getElementById("message").innerHTML=data.detail;

    }

});