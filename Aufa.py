#algebra
def algebra():
     ('symbols : letter = variabel/unknown number/symbols : example : a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z')
    
#expresion of algebra 
def expresion ():
     ('variabel + number) * (variabel + number)')

#simplify
def simplify ():
    '(variabel * variabel) + (variabel *  number)+(variabel * variabel)+(variabel * number)'
from sympy import symbols, expand


letter = input("enter the variable :")
second = int(input("enter the first number : "))
third = int(input("enter the second number :"))

print("simplify the algebra")

variabel = symbols(letter)

expr = (variabel + second) * (variabel + third)

print("expanded algebra:", expand(expr))
print("numeric result:", expr.subs(variabel, second))
result = f"({letter} + {second})({letter} + {third})"
print (" result :", result)
