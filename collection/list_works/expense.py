expense=[870,670,780,1200,1300,1400,870]

# total =0

# for exp in expense:

#     total+= exp

#     avg = total/len(expense)
# if exp > avg:
#         print("expense is greater than average", exp)
# else:        
#         print("expense is less than average", exp)


costly_expense = expense[0]

for exp in expense:
       if exp > costly_expense:
              costly_expense = exp
print("costly expese is",costly_expense)


cheap_expense =expense[0]

for exp in expense:
       if exp < cheap_expense:
              cheap_expense = exp
print("cheap expese is",cheap_expense)