# -*- coding: utf-8 -*-
"""
Created on Thu Oct  1 19:42:10 2026

@author: jkelley16
"""

def weight():
    try:
       lb=float(input('enter pounds'))
       kg=lb*0.45359237
       print('kilograms is',kg)
    except:
        print('input error')
def volume():
    try:
        Q=float(input('enter quarts'))
        L=Q*0.946353
        print('quarts is',L)
    except:
        print('input error')
        return()
def main():
    try:
        A=float(input('enter a acres'))
        H=A*0.4047
        print('hectares is',H)
    except:
        print('input error')
main()
weight()
volume()


    
    
    
    