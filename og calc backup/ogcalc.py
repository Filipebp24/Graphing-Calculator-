from sympy import sqrt
import numpy as np 
import matplotlib.pyplot as plt
import tkinter as tk 


equation = input("Enter your Ellips equation")

def parse_EQ(equation):
        equation = equation.replace(" ", "")
        parse = {}
        num = ""
        for char in equation:
            if char.isdigit():
                num += char 
            else:
                if num != "":
                    parse[len(parse)] = num 
                    num = ""
                parse[len(parse)] = char
            
        if num != "":
            parse[len(parse)] = char 

        
        return parse

parsed_data = parse_EQ(equation)

h = int(parsed_data[3])
k = int(parsed_data[13])
a = int(parsed_data[8])
b = int(parsed_data[18])
c = None


def check_sign(parsed_data, h, k):
    sign1 = parsed_data[2]
    sign2 = parsed_data[12]
    if sign1 != '-':
        h = -h
    if sign2 != '-':
        k = -k

    return h, k

h, k = check_sign(parsed_data, h, k)

def is_hori_or_vert(a, b):
    H = False
    V = False
    if a > b:
        H = True
    else:
        V = True 
        a, b = b, a

    return a, b, V, H

a1, b1, is_vert, is_hori = is_hori_or_vert(a, b)

def graph_ellips (h, k, a1, b1, is_vert, is_hori):

    foci_x1 = None 
    foci_x2 = None 
    foci_y1 = None 
    foci_y2 = None 

    if is_hori == True:
        print("Ellips is Horizontal")
    elif is_vert == True:
        print("Ellips is Vertical")
    
    print(f"Center of the ellips is: ({h}, {k})")

    a_square = np.sqrt(a1)
    b_square = np.sqrt(b1)
    
    c = a1 - b1 

    c_symp_sqrt = sqrt(c)
    c_squared = np.sqrt(c)

    print(f"a = {a_square} \nb = {b_square} \nc = {c_symp_sqrt} ")

    if is_hori == True:
        print(f"Foci = ({h} +- {c_symp_sqrt}, {k})")

        foci_x1 = (h) + c_squared
        foci_x2 = (h) - c_squared

        print(f"Foci 1 x cord: {foci_x1} \nFoci 2 x cord: {foci_x2}")
    
    elif is_vert ==True:
        print(f"Foci = ({h}, {k} +- {c_symp_sqrt})")

        foci_y1 = (k) + c_squared
        foci_y2 = (k) - c_squared

        print(f"Foci 1 y cord: {foci_y1} \nFoci 2 y cord: {foci_y2}")
    
    return foci_x1, foci_x2, foci_y1, foci_y2, a_square, b_square, c_squared

foci_x1, foci_x2, foci_y1, foci_y2, a_square, b_square, c_squared = graph_ellips(h, k, a1, b1, is_vert, is_hori)

verteci_x1 = (h) + a_square
verteci_x2 = (h) - a_square
verteci_y1 = (k) + a_square
verteci_y2 = (k) - a_square

plt.axhline(0, color = 'black')
plt.axvline(0, color = 'black')

t = np.linspace(0, 2 * np.pi, 360)

if is_hori == True:
    x = h + a_square * np.cos(t)
    y = k + b_square * np.sin(t)

    plt.plot([verteci_x1, verteci_x2], [k, k], 'g-')
    plt.plot([foci_x1, foci_x2], [k, k], 'b^', label = f"Foci ({foci_x1}, {k}), ({foci_x2}, {k})")

elif is_vert == True:
    x = h + b_square * np.cos(t)
    y = k + a_square * np.sin(t)

    plt.plot([h, h], [verteci_y1, verteci_y2], 'g-')
    plt.plot([h, h], [foci_y1, foci_y2], 'b^', label = f"Foci ({h}, {foci_y1}), ({h}, {foci_y2})")

plt.plot(x, y)

plt.plot(h, k, 'ro', label = f"Canter ({h}, {k})")


plt.axis('equal')
plt.grid(True)
plt.legend(loc='upper right')
plt.title('Ellipse')

plt.show()
