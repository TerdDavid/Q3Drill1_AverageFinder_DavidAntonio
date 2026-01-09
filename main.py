from pyscript import document, display

def calculate_average(e): #we put e for event holding
    num1= float(document.getElementById("sem1").value)
    num2= float(document.getElementById("sem2").value)

    result = num1 + num2
    average = result / 2
    display(average, target="average-result")

    if average >= 75:
        display("You passed!", target="average-result")
    else:
        display("You failed!", target="average-result")