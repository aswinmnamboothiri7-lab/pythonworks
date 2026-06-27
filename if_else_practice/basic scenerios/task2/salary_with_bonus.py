salary=(int(input("enter your salary:")))
if salary<20000:
    bonus=(20/100)*salary
    salary=(salary+bonus)
    print(salary)

elif  salary>20000 or salary<50000:
         bonus=(10/100)*salary
         salary=(salary+bonus)
         print(salary)
elif salary>50000:
    bonus=(5/100)*salary
    salary=(bonus+salary)
    print(salary)