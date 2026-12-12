# -*- coding: utf-8 -*-
"""
Created on Tue Sep 15 18:58:17 2026

@author: jkelley16
"""

ans="y"
burned=0.0
while((ans=='y') or (ans=='Y')):
    print('-----')
    print('table code: m=multiple')
    calories=4.33
    sminutes=(input('enter a number'))
    minutes=float(sminutes)
    if minutes<5:
        print('minutes must be greater than 5')
    else:
        if minutes==0:
            print('minutes cannot be blank')
        else:
            if minutes==-20:
                print('must be greater than 5')
            else:
                if sminutes.isspace():
                    print('minutes cannot be blank')
                else:
                    starttime=5
                    while starttime<=minutes:
                        calories=starttime*4.33
                   
                        print('minutes ',starttime,' calories ',calories)
                        starttime=starttime+5
    ans=input('run again y/n')
print('done')
    
                         
                    