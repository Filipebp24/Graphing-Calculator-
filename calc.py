
from sympy import sqrt
import numpy as np 
import matplotlib.pyplot as plt
import tkinter as tk 
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class EllipseCalc:

    def __init__(self, equation, canvas_frame, text_box):
        self.equation = equation 
        self.canvas_frame = canvas_frame
        self.text_box = text_box
        self.parsed_data = self.parse_EQ(equation)

        if self.parsed_data[0] != "(" or self.parsed_data[1] == "x":
            self.h, self.k, self.a, self.b = self.check_ceter00()
        else:
            self.h = int(self.parsed_data[3])
            self.k = int(self.parsed_data[13])
            self.a = int(self.parsed_data[8])
            self.b = int(self.parsed_data[18])

        self.h, self.k = self.check_sign()
        self.a1, self.b1, self.is_vert, self.is_hori = self.is_hori_or_vert()

        self.foci_x1, self.foci_x2, self.foci_y1, self.foci_y2, self.a_square, self.b_square, self.c_squared, self.result = self.graph_ellips()
        
        self.text_box.insert(tk.END, self.result)
        
        self.plot()

    def parse_EQ(self, equation):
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

    def check_ceter00(self):
            self.h = 0
            self.k = 0 
            self.a = int(self.parsed_data[4])
            self.b = int(self.parsed_data[10])
        
            return self.h, self.k, self.a, self.b
       
    def check_sign(self):
        h, k = self.h, self.k

        sign1 = self.parsed_data[2]
        sign2 = self.parsed_data[12]

        if sign1 != '-':
            h = -h
        if sign2 != '-':
            k = -k

        return h, k

    def is_hori_or_vert(self):
        a, b = self.a, self.b
        H = False
        V = False
        if a > b:
            H = True
        else:
            V = True 
            a, b = b, a

        return a, b, V, H

    def graph_ellips (self):

        foci_x1 = None 
        foci_x2 = None 
        foci_y1 = None 
        foci_y2 = None 
         
        result = ""

        if self.is_hori == True:
           result += "Ellips is Horizontal\n"
        elif self.is_vert == True:
           result += "Ellips is Vertical\n"
        
        
        result += f"Center of the ellips is: ({self.h}, {self.k})\n"

        a_square = np.sqrt(self.a1)
        b_square = np.sqrt(self.b1)
        
        c = self.a1 - self.b1 
    
        c_symp_sqrt = sqrt(c)
        c_squared = np.sqrt(c)

        result += f"a = {a_square} \nb = {b_square} \nc = {c_symp_sqrt}\n"

        if self.is_hori == True:
            result += f"Foci = ({self.h} +- {c_symp_sqrt}, {self.k})\n"

            foci_x1 = (self.h) + c_squared
            foci_x2 = (self.h) - c_squared

            result += f"Foci 1 x cord: {foci_x1} \nFoci 2 x cord: {foci_x2}\n"
        
        elif self.is_vert ==True:
            result += f"Foci = ({self.h}, {self.k} +- {c_symp_sqrt})\n"

            foci_y1 = (self.k) + c_squared
            foci_y2 = (self.k) - c_squared

            result += f"Foci 1 y cord: {foci_y1} \nFoci 2 y cord: {foci_y2}\n"
        
        return foci_x1, foci_x2, foci_y1, foci_y2, a_square, b_square, c_squared, result

    def plot(self):
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()


        verteci_x1 = (self.h) + self.a_square
        verteci_x2 = (self.h) - self.a_square
        verteci_y1 = (self.k) + self.a_square
        verteci_y2 = (self.k) - self.a_square

        fig, ax = plt.subplots()

        plt.axhline(0, color = 'black')
        plt.axvline(0, color = 'black')

        t = np.linspace(0, 2 * np.pi, 360)

        if self.is_hori == True:
            x = self.h + self.a_square * np.cos(t)
            y = self.k + self.b_square * np.sin(t)

            plt.plot([verteci_x1, verteci_x2], [self.k, self.k], 'g-')
            plt.plot([self.foci_x1, self.foci_x2], [self.k, self.k], 'b^', label = f"Foci ({self.foci_x1}, {self.k}), ({self.foci_x2}, {self.k})")

        elif self.is_vert == True:
            x = self.h + self.b_square * np.cos(t)
            y = self.k + self.a_square * np.sin(t)

            plt.plot([self.h, self.h], [verteci_y1, verteci_y2], 'g-')
            plt.plot([self.h, self.h], [self.foci_y1, self.foci_y2], 'b^', label = f"Foci ({self.h}, {self.foci_y1}), ({self.h}, {self.foci_y2})")

        plt.plot(x, y)

        plt.plot(self.h, self.k, 'ro', label = f"Canter ({self.h}, {self.k})")


        plt.axis('equal')
        plt.grid(True)
        plt.legend(loc='upper right')
        plt.title('Ellipse')

        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


 



    