nums=[2,3,4,5,6,7,8,9,4,1]
# def reverse_arr(nums,left,right):
#     if left>=right:
#         return
#     else:
#         nums[left],nums[right]=nums[right],nums[left]
#         reverse_arr(nums,left+1,right-1)

# reverse_arr(nums,0,len(nums)-1)
# print(nums)


#Uusing loops(while) only
left=0
right=len(nums)-1
while left<right:
    nums[left],nums[right]=nums[right],nums[left]
    left+=1
    right-=1
print(nums)