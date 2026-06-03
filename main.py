#binary search upper bound / lower bound
arr= list(map(int, input("Enter values:").split()))
target= int(input("Enter target:"))
left= 0
right= len(arr)-1
ans= len(arr)
while left<=right:
    mid=(left+right)//2
    if arr[mid]> target:  #upper bound if arr[mid]> target:
        ans= mid
        right= mid-1
    else:
        left=mid+1
print("lower bound", ans)