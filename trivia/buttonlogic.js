document.addEventListener('DOMContentLoaded', function() {
    const button_div = document.getElementById('buttoncontainer');
    const buttons = button_div.querySelectorAll('button');
    const checkone = document.getElementById('check1')
    buttons.forEach(button => {
    button.addEventListener('click', function(event){
        if (this.id == 'q1a2') {
            buttons.forEach(button => {
                if (button.id !== this.id)
                    button.style.backgroundColor = '#d9edff'
            });
            this.style.backgroundColor = 'green';
            checkone.innerHTML = "CORRECT!";

        } else {
            buttons.forEach(button => {
                if (button.id !== this.id) {
                    button.style.backgroundColor = '#d9edff'
                }
            });
            document.getElementById('q1a2').style.backgroundColor='#d9edff';
            this.style.backgroundColor = 'red';
            checkone.innerHTML = "INCORRECT!";

        }
        });
    });
});

document.addEventListener('DOMContentLoaded', function() {
    document.querySelector('#q2').addEventListener('click', function() {
        const checktwo = document.getElementById('check2');
        const textin = document.getElementById('textin');
            if (textin.value.trim().toLowerCase() === 'shakespeare') {
                checktwo.innerHTML = "CORRECT!";
                document.querySelector('#q2').style.backgroundColor = 'green';
            } else {
                checktwo.innerHTML = "INCORRECT!";
                document.querySelector('#q2').style.backgroundColor = 'red';
            }
    });

});


