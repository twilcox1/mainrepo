const button_div = document.getElementById('buttoncontainer');
const buttons = button_div.querySelectorAll('button');
const checkone = document.getElementById('check1')

document.addEventListener('DOMContentLoaded', function() {
    buttons.forEach(button => {
    button.addEventListener('click', function(event){
        if (this.id == 'q1a2') {
            checkone.innerHTML = "CORRECT!";

        } else {
            checkone.innerHTML = "INCORRECT!";
        }
        });
    });
});
