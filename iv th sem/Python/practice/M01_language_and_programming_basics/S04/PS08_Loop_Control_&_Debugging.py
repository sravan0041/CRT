'''
types of errors:
1) syntax error-->missing of colons,missing of indentation
2) run-time error-->any num is divided by zero
3) logical error--> missing of logics

Debugging Techniques:

1) print() -->Run the code line by line
2)try-except
3)using pdb

pdb commands:
1)n-->execute in the next line
2)p variable-->to print value of a variable
3)l
4)c
5)s
6)r
7)h
8)q
'''
'''try:
    a = int(input())
    print(10/a)
except ZeroDivisionError:
    print("canot divisible by zero")
except ValueError:
    print("Invalid input")
    '''
import pdb
def add(a,b):
    pdb.set_trace()
    return a+b
a = int(input())
b= int(input())
print(add(a.b))
    
