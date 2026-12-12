# -*- coding: utf-8 -*-
"""
Created on Tue Sep  8 18:40:56 2026

@author: jkelley16
"""

name=input('enter name')
lenname=len(name)
if lenname==0:
    print('can not be blank')
else:
    if name.isspace():
        print('cannot be blank')
    else:
        if lenname<3:
            print('name to short')
        else:
            if name.isalpha():
                print('valid')
            else:
                print('must be alphabetic')
                
                
accnumb=input('enter number')
lennumb=len(accnumb) 
if lennumb==0:
    print('cannot be blank')
else:
    if accnumb.isspace():
        print('cannot be blank')
    else:
        if lennumb!=9:
            print('must be 9 digits')
        else:
            if accnumb.isalpha():
                print('must be numeric')
            else:
                print('valid')


amount=input('enter amount')
lenamount=len(amount)
if lenamount<=0:
    print('can not be blank')
else:
    if amount.isspace():
        print('cannot be blank')
    else:
        famount=float(amount)
        if famount<0:
            print('cannot be negative')
        else:
            if famount==0:
                print('cannot be zero')
            else:
                print('valid')
                
                
                
            
              
                  
                















