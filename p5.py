# -*- coding: utf-8 -*-
"""
Created on Thu Sep 10 20:04:41 2026

@author: jkelley16
"""

print('table codes:a=add.s=subtract,m=multiple,d=divide')
code=input('select table code')
numb=float(input('enter number for table'))
if code=="A":
    for x in range(1,11,1):
       t=x+numb
       print(t,' = ',numb,' + ',x)
       
if code=="S":
    for x in range(1,11,1):
        t=x-numb
        print(t, ' = ',numb, ' - ',x)
        
if code=="M":
    for x in range(1,11,1):
        t=x*numb
        print(t, ' = ',numb, ' * ',x)
        
if code=="D":
    for x in range(1,11,1):
        t=x/numb
        print(t, ' = ',numb, ' / ',x)
        
        
        
            
       


        
