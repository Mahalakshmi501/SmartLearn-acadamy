// Pinky Marriage Bureau - Simple JavaScript for Beginners

document.addEventListener("DOMContentLoaded", function () {
  console.log("Website loaded!");

  // Simple form validation
  const forms = document.querySelectorAll("form");
  forms.forEach((form) => {
    form.addEventListener("submit", function (e) {
      const inputs = this.querySelectorAll(
        "input[required], textarea[required]",
      );
      let isValid = true;

      inputs.forEach((input) => {
        if (input.value.trim() === "") {
          isValid = false;
          input.style.borderColor = "red";
        } else {
          input.style.borderColor = "";
        }
      });

      if (!isValid) {
        e.preventDefault();
        alert("Please fill all required fields!");
      }
    });
  });
});
