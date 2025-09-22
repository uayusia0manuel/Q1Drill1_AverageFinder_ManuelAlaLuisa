from pyscript import display 
from js import document

def avg(e):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    #for average computation
    avg_score = (num1 + num2)/2

    if avg_score >=75:
        message = "Passed"
    else:
        message = "Failed"

    #displays message
    display(f"Average: {avg_score} - {message}", target="output1")