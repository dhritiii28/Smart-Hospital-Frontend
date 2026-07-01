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

    try{

        const response=await fetch(API+"/profile",{

            headers:{

                "Authorization":"Bearer "+token

            }

        });

        if(!response.ok){

            throw new Error();

        }

        const data=await response.json();

        document.getElementById("patient_name").innerHTML=data.patient_name;

        document.getElementById("role").innerHTML=data.role;

        document.getElementById("username").innerHTML=data.username;

        document.getElementById("age").innerHTML=data.age;

        document.getElementById("gender").innerHTML=data.gender;

        document.getElementById("blood_group").innerHTML=data.blood_group;

        document.getElementById("mobile").innerHTML=data.mobile;

        document.getElementById("email").innerHTML=data.email;

    }

    catch{

        localStorage.removeItem("token");

        window.location.href="index.html";

    }

}

loadProfile();