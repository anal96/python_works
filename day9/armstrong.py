#armstrong number
#find the count the and find the expontent and find the sum of the digit with expont and compare with the original number
#tommow , mcq: operators , descsion making, operator precedence 
#eg 153 = 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153

number = 153

original_number = number

sum =0

product =1

while(number!=0):

    digit = number%10

    cube = digit**3

    sum += cube

  

    number = number//10



if sum == original_number:

        print("the given number is armstrong number")

else:    

        print("the given number is not armstrong number")
