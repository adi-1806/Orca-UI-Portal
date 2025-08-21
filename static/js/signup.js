document.getElementById("signupForm").addEventListener("submit", async function(event) {
    event.preventDefault();
  
    const form = event.target;
    const formData = new FormData(form);
  
    try {
      const response = await fetch(form.action, {
        method: "POST",
        body: formData
      });
  
      if (response.redirected) {
        // If backend redirects to login, show success message then go
        if (response.url.includes("error=")) {
          document.getElementById("message").innerText = "Email already registered. Try to login.";
        } else {
          window.location.href = response.url; // Redirect to login
        }
      } else {
        document.getElementById("message").innerText = "Unexpected error. Please try again.";
      }
    } catch (err) {
      document.getElementById("message").innerText = "Something went wrong: " + err.message;
    }
  });
  