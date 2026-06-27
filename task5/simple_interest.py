"""
 Simple Interest Calculator
   Create a function to calculate simple interest using principal, rate, and time.
S.I. = (P × R × T)/100
"""
def simple_interest(principal,rate,years):
    result=(principal*rate*years)/100
    return result
print (simple_interest(2000,7,2))
print (simple_interest(10000,7,2))
