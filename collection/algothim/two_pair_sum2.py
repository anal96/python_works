arr=[2,3,4,5]

target =8

for num in arr:
    difference= target -num#taking the difference of target and num

    if difference in arr and difference!=num:#if difference is in arr and difference is not equal to num
        print(num ,difference)#so we can find the pair 