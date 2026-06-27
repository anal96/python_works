arr=[2,3,4,5]
#i=0
#j=1

target =8

length=len(arr)-1#for adjusting the index

for i in range(0,length):#i=0 to 3-1
    for j in range(i+1,length+1):#i+1 to 4-1
        current_sum=arr[i]+arr[j]#2+3

        if target == current_sum:
            print(current_sum,"=",arr[i],arr[j])

