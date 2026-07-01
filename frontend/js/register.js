const API = "http://127.0.0.1:8000";

document.getElementById("registerForm").addEventListener("submit", async function(e){

    e.preventDefault();

    const patient = {

        username: document.getElementById("username").value,

        password: document.getElementById("password").value,

        role: document.getElementById("role").value,

        patient_name: document.getElementById("patient_name").value,

        age: Number(document.getElementById("age").value),

        gender: document.getElementById("gender").value,

        blood_group: document.getElementById("blood_group").value,

        mobile: document.getElementById("mobile").value,

        email: document.getElementById("email").value

    };

    try{

        const response = await fetch(API+"/register",{

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify(patient)

        });

        const data = await response.json();

        if(response.ok){

            document.getElementById("message").style.color="green";

            document.getElementById("message").innerHTML=data.message;

            setTimeout(()=>{

                window.location.href="index.html";

            },1500);

        }

        else{

            document.getElementById("message").style.color="red";

            document.getElementById("message").innerHTML=data.detail;

        }

    }

    catch(error){

        document.getElementById("message").style.color="red";

        document.getElementById("message").innerHTML="Server Error";

    }

});