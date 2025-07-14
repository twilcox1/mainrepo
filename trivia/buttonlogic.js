document.addEventListener('DOMContentLoaded', function() {
    const button_div = document.getElementById('buttoncontainer');
    const buttons = button_div.querySelectorAll('button');
    const checkone = document.getElementById('check1')
    buttons.forEach(button => {
    button.addEventListener('click', function(event){
        if (this.id == 'q1a2') {
            this.style.backgroundColor = 'green';
            checkone.innerHTML = "CORRECT!";

        } else {
            document.getElementById('q1a2').style.backgroundColor='
            this.style.backgroundColor = 'red';
            checkone.innerHTML = "INCORRECT!";

        }
        });
    });
});
