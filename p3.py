# -*- coding: utf-8 -*-
"""
Created on Thu Sep  3 19:12:41 2026

@author: jkelley16
"""

pounds=float(input('enter a number'))
grosssales=pounds*.99


if( pounds>=10) and pounds<100:
    discount = 0.1 
else:
    if(pounds>=100) and pounds<1000:
        discount = 0.2 
    else:
        if(pounds>=1000) and pounds<10000:
            discount = 0.3 
        else:
            if(pounds>=10000) and pounds<100000:
                discount = 0.4
            else:
                discount = 0
discountdollar=grosssales*discount
final=grosssales-discountdollar

print('gross sales',grosssales)
print('discount',discountdollar)
print('final amount',final)


    
print(discount)
