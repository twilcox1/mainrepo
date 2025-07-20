document.addEventListener("DOMContentLoaded", () => {
    const zipinput = document.getElementById("zipcode_input");
    const productinput = document.getElementById("product_entry");

    zipinput.addEventListener("input", () => {
        if (zipinput.checkValidity()) {
            zipinput.classList.remove("ring-red-500", "ring-2");
            zipinput.classList.add("ring-1", "ring-green-500")
            productinput.classList.remove("hidden")
        } else {
            zipinput.classList.add("ring-2", "ring-red-500")
            productinput.classList.add("hidden")
        }

    });


});
