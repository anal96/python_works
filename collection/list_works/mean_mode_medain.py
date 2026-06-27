# number=[10,11,12,7,8,9,10,11,15]#add 

# #find mean ,medain ,mode

# total =0
# for num in number:
#     total+=num
# mean=total/len(number)
# print("mean is",mean)


# #medain
# number.sort()
# length =len(number)-1#index starts from 0

# mid = length//2

# print("medain is",number[mid])


#mode
number=[10,11,12,7,8,9,10,11,15]
max_freq_count=number.count(number[0])#11
max_freq_number=number[0]#11

for num in number:#11
    if number.count(num)>max_freq_count:#11>10
        max_freq_count=number.count(num)
        max_freq_number=num
print("mode is ",max_freq_number)
