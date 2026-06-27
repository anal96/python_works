arr=[1,2,3,4,5]

target =8

left=0
right=len(arr)-1

while left<right:
    cur_sum=arr[left]+arr[right]

    if cur_sum==target:
        print(arr[left],arr[right])
        left+=1
        right-=1

    elif cur_sum<target:
        left+=1# for chnage to  the next value

    elif cur_sum>target:
        right-=1# for getting the descdeing  order right  side value 

