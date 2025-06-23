    const form = document.getElementById("multiStepForm");
    const formInner = document.getElementById("formInner");

    const fullname = document.getElementById("fullname");
    const email = document.getElementById("email");
    const phone = document.getElementById("phone");
    const date = document.getElementById("date");
    const time = document.getElementById("time");

    const nextBtn = document.getElementById("nextBtn");
    const backBtn = document.getElementById("backBtn");

    function checkInputs() {
      if (fullname.value.trim() &&
          email.value.trim() &&
          phone.value.trim() &&
          date.value &&
          time.value) {
        nextBtn.disabled = false;
      } else {
        nextBtn.disabled = true;
      }
    }

    [fullname, email, phone, date, time].forEach(input =>
      input.addEventListener("input", checkInputs)
    );

    nextBtn.addEventListener("click", () => {
      formInner.style.transform = "translateX(-50%)";
    });

    backBtn.addEventListener("click", () => {
      formInner.style.transform = "translateX(0%)";
    });

    form.addEventListener("submit", (e) => {
      // e.preventDefault();
      const selectedDoctor = document.querySelector('input[name="doctor"]:checked');
    });

    function openModal() {
      document.getElementById('emergencyModal').style.display = 'flex';
    }

    function closeModal() {
      document.getElementById('emergencyModal').style.display = 'none';
    }

    function submitEmergency(event) {
      // event.preventDefault();
      const message = document.getElementById('emergencyText').value;
      if (message.trim() !== "") {
        // alert("Emergency submitted:\n\n" + message);
        closeModal();
      }
    }