const API = "http://127.0.0.1:8000";

document.getElementById("loginForm").addEventListener("submit", async function(e){

    e.preventDefault();

    const username = document.getElementById("username").value;

    const password = document.getElementById("password").value;

    try{

        const response = await fetch(API + "/login",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                username,

                password

            })

        });

        const data = await response.json();

        if(response.ok){

            localStorage.setItem("token",data.access_token);

            window.location.href="dashboard.html";

        }

        else{

            document.getElementById("message").innerHTML=data.detail;

            document.getElementById("message").style.color="red";

        }

    }

    catch(error){

        document.getElementById("message").innerHTML="Server Error";

        document.getElementById("message").style.color="red";

    }

});