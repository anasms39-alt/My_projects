from sre_compile import isstring
from click import getchar
import sympy as sp
from sympy.plotting import plot3d
import random
import numpy as np
import time
import subprocess, os

#Initializations
f = 0
x,y,w1,w2 = sp.symbols('x y w1 w2',real=True)
eq = 0

def display(text):
    '''Clear Screen and display the system logo'''
    subprocess.run("cls" if os.name =="nt" else "clear",shell=True)
    print(text)
    time.sleep(3)
    subprocess.run("cls" if os.name =="nt" else "clear",shell=True)
    
    
    print(r''' 
   ################################################################################                              
    ____    ____   ____   ____   _____    ___   _______ _____   _____      
   |    |  |    | |      |     \   |    /     \    |      |    /     \   | \   |
   |____|  |____| |____  |     |   |   |           |      |   |       |  |  \  |
   |       |  \   |      |     |   |   |           |      |   |       |  |   \ |
   |       |   \  |____  |____ / __|__  \ ___ /    |    __|__  \_____/   |    \| 
                                              
                   ____              ____  _______  _____
                  |    \  \     /   |    \    |    |       |\    /|   
                  |____    \   /    |____     |    |_____  | \  / |
                       |     |           |    |    |       |  \/  |  
                  \____|     |      \____|    |    |_____  |      |
          
   #################################################################################       
          ''',end='\n\n')

def critic_points():
    
    results = sp.solve([sp.diff(eq, w1), sp.diff(eq, w2)], [w1, w2],dict=True)

    if len(results) == 1 :
        if len(results[0]) == 1:
            return tuple([(results[0][w1],w2)])
        else:
            return tuple([(results[0][w1],results[0][w2])])
    
    else:
        return tuple((results[i][w1], results[i][w2]) for i in range(len(results)))

def hessian_metrix() -> sp.Matrix :

    ''' Count the Hessian Metrix of the prediction function '''

    H = sp.Matrix(
        [[sp.diff(eq, w1, w1), sp.diff(eq, w1, w2)],
        [sp.diff(eq, w2, w1), sp.diff(eq, w2, w2)]]
    )

    return H

def monage_notations(a, b):
    second_derivatives = hessian_metrix()
    r = second_derivatives[0, 0].subs({w1:a, w2:b})
    t = second_derivatives[1, 1].subs({w1:a, w2:b})
    s = second_derivatives[1, 0].subs({w1:a, w2:b})

    if (r*t - s**2) > 0:
        if r >=0 :
            return -1
        else:
            return 1
    elif (r*t - s**2) > 0:
        return 0
    else:
        return None


def method_monage():
    extrem = np.array([1,2],ndmin=2)

    cp_arr= critic_points() 
    print(cp_arr) 

    for elem in cp_arr  :
        if elem :
            test = monage_notations(elem[0],elem[1])

            if test == -1 :
                extrem = np.append(extrem, np.array(elem,ndmin=2), axis=0)

            elif test == None :
                extrem = np.append(extrem,method_equation('Min', elem),axis=0)
    
    extrem = np.delete(extrem,0,axis=0)  
    return extrem


def method_equation(extremum, cp):
    extrem = np.array([1,2],ndmin=2)
    print(extrem)
    

    if extremum == 'Min' and cp :
        eq_x_y = eq.subs({w1:cp[0], w2:cp[1]})

        W1_vals = np.linspace(-10, 10, 100)
        W2_vals = np.linspace(-10, 10, 100)

        W1, W2 = np.meshgrid(W1_vals, W2_vals)
        ineq = sp.lambdify((w1, w2),eq, 'numpy')
        interval = (ineq(W1,W2)>=eq_x_y)

        if interval.sum() == interval.size :
            extrem = np.append(extrem, np.array(cp,ndmin=2),axis=0)


    elif extremum == 'Max' and cp :
        eq_x_y = eq.subs({w1:cp[0], w2:cp[1]})

        W1_vals = np.linspace(-10, 10, 100)
        W2_vals = np.linspace(-10, 10, 100)

        W1, W2 = np.meshgrid(W1_vals, W2_vals)
        ineq = sp.lambdify((w1, w2),eq, 'numpy')
        interval = (ineq(W1,W2)>=eq_x_y)

        if interval.sum() == interval.size :
            extrem = np.append(extrem, np.array(cp,ndmin=2),axis=0)

    extrem = np.delete(extrem,0,axis=0)               
    return extrem
                


def main_program():
    display("Loading......................")

    print("\t1.Add a prediction function\n\t2.Use prediction function\n\t3.Show Plots\n\t4.Exit")
    choice = input("\nWhat's your choice: ")

    if choice == '4':
        display("Loading......................")

        print("Saving Data......................")
        time.sleep(3)
        print("Shutting down")
        time.sleep(2)

        exit(0)

    elif choice == '1':
        display("Loading......................")

        global f,eq,x,y,w1,w2
        f = sp.sympify(input("Enter the prediction function: "),locals={'x':x, 'y':y, 'w1':w1, 'w2':w2})

        exp_data = {
            1 : (2, 1, 5),
            2 : (1, 2, 4),
            3 : (1, 1, 3)
        }

        print("Searching for the best model........")
        time.sleep(2)
        
        print("Calculating the squared error loss function...........")
        time.sleep(2)

        eq = w1**3 - 3*w1*w2 + w2**3

        # for n in exp_data.values() :
        #     eq += (f.subs({x:n[0], y:n[1]}) - n[2] )**2  

        print("Searching Minimums for the error function...........")
        time.sleep(3)
        
        local_minimums = method_monage()
        print(local_minimums)
        min_used = random.choice(local_minimums)


        print("Updating the predicion function with results...........")
        time.sleep(2)

        
        f.subs({w1:min_used[0], w2:min_used[1]})

        print("Operation finished Successfully!")
        print(f"Final form of the prediction function: {f}")

        print("Click to return use to main menu or enter 0 to exit.... ")
        
        if getchar() == '0':
            exit(0)
        else:
            main_program()    

    elif choice == '2':
        while True:
            display("Loading......................")
            print(f"You're prediction function: {f}\n\n")
            rh = float(input("Enter the number of revision hours (x) :"))
            sh = float(input("Enter the number of sleep hours (y) :"))

            note = f.subs({x:rh, y:sh})
            print(f"Predicted Note is: {note}")

            choice = input("\nDo you want to use it again: ")
            
            if isstring(choice) and (choice.lower() in {'n','no'}):
                break

        main_program()    


    elif choice ==  '3':
        display("Loading......................")

        print("\t1.Prediction Function")
        print("\t2.Squared error loss Function")

        print("Enter 1 or 2 to see the function you want or anything else to return to main menu:")

        while True :
            if getchar() == '1':
                plot3d(f, (x, -100, 100), (y, -100, 100))
            elif getchar() == '2': 
                plot3d(eq, (w1, -100, 100), (w2, -100, 100))
            else:
                main_program()

    else:
        display("Wrong choice!!! Please Enter one the choice in The main menu")
                

main_program()      









    