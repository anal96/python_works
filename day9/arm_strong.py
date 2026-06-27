number = int(input("Enter a number..:"))

number_copy = number

digit_count =0

while(number!=0):

    digit_count +=1

    number = number//10


total =0
final_ans = number_copy
while(number_copy!=0):

    digit = number_copy%10

    expo = digit**digit_count

    total +=expo

    number_copy = number_copy//10

if total == final_ans:
    print("the given number is armstrong number",total)
else:
     print("the given number is not armstrong number",total)