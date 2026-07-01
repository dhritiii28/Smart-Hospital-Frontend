const API = "http://127.0.0.1:8000";

const token = localStorage.getItem("token");

if(!token){

    window.location.href="index.html";

}

// Logout

document.getElementById("logoutBtn").onclick=function(){

    localStorage.removeItem("token");

    window.location.href="index.html";

}

// Load Profile

async function loadProfile(){

    const response = await fetch(API+"/profile",{

        headers:{

            "Authorization":"Bearer "+token

        }

    });

    if(response.ok){

        const data=await response.json();

        document.getElementById("welcomeMessage").innerHTML=

        "Welcome, "+data.patient_name;

    }

    else{

        localStorage.removeItem("token");

        window.location.href="index.html";

    }

}

loadProfile();

// Protected Route

document.getElementById("protectedCard").onclick=async function(){

    const response=await fetch(API+"/protected",{

        headers:{

            "Authorization":"Bearer "+token

        }

    });

    const data=await response.json();

    if(response.ok){

        document.getElementById("protectedMessage").style.color="green";

        document.getElementById("protectedMessage").innerHTML=

        "✔ Token Verified Successfully";

    }

    else{

        document.getElementById("protectedMessage").style.color="red";

        document.getElementById("protectedMessage").innerHTML=

        data.detail;

    }

}