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

const uploadBtn = document.getElementById("uploadBtn");
const message = document.getElementById("message");

uploadBtn.addEventListener("click", async function (event) {

    event.preventDefault();

    // Clear previous message
    message.innerHTML = "";
    message.className = "message-box";

    const file = document.getElementById("reportFile").files[0];

    if (!file) {

        message.className = "message-box message-error";
        message.innerHTML = "❌ Please select a file before uploading.";

        return;
    }

    uploadBtn.disabled = true;
    uploadBtn.innerHTML = "Uploading...";

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch(API + "/upload_report", {

            method: "POST",

            headers: {
                "Authorization": "Bearer " + token
            },

            body: formData

        });

        const data = await response.json();

        console.log("Response:", response);
        console.log("Data:", data);

        if (response.ok) {

            message.className = "message-box message-success";

            alert("Upload successful!");

        } else {

            message.className = "message-box message-error";

            message.innerHTML = `
                ❌ <strong>Error!</strong><br><br>
                ${data.detail}
            `;

        }

    } catch (error) {

        console.error(error);

        message.className = "message-box message-error";

        message.innerHTML = `
            ❌ Something went wrong while uploading the file.
            <br><br>
            Please try again.
        `;

    } finally {

        uploadBtn.disabled = false;
        uploadBtn.innerHTML = "Upload Report";

    }

});