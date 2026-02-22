#function 1
"""
def greeting(name):
    print(f"hello,{name}")
name=str(input("whats ya name "))
greeting(name)  
""" 

#function 2
def check_weather(temperature):
    if temperature > 25:
        print("hot")
    else:
        print("normal")
#dekho default values are written aftewards in order in func parameter
#(just syntax things)

temperature = int(input("so what is temp today"))       
check_weather(temperature)

#func 3 - returning multiple values
def simple_func():
    list=[0, 1, 2, 3, 4, 5]
    first_num=list[0]
    last_num=list[-1]
    return first_num, last_num
    
f, l = simple_func()
print(f,l)
"""
module-file/toolbox
ex.- import math -> math.sqrt(16)
or something specific -> from math import sqrt, pi -> sqrt(16)
package-multiple files/toolboxes
function- reusable block of code/ tools in the toolbox
classes - blueprint of objects/later....

"""