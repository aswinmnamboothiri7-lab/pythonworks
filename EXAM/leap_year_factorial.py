def find_leap_year(year):
    if year%100==0 and year%400==0 or year%100!=0 and year%4==0:
        return True
    
    
    else:
        return False
    
    
print(find_leap_year(1900))
print(find_leap_year(2004))