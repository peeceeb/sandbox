def calculate(number, power):
     if power==0:
        return 1
     if power==1:
         return number
     if power<0:
         return 1/(number)*calculate(number,power+1)
     return number*calculate(number,power-1)

print(calculate(2,-3))
         
       
