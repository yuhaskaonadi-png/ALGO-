#Q1

arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print("Array elements are:")
for i in range(len(arr)):
    print(arr[i])

#Q2

arr= [10,20,30,40,50,60,70,80,90,100]
print("Original array:")
print(arr)
element= int(input("Enter the element to insert:"))
index= int(input("Enter the index to insert the element:"))

arr.append(0)
for i in range(len(arr)-1, index, -1):
    arr[i] = arr[i-1]
arr[index] = element
print("Array after insertion:")
print(arr)

#Q3

arr= [10,20,30,40,50,60,70,80,90,100]
print("Original array:")
print(arr)

index= int(input("Enter the index to delete the element:"))
for i in range(index, len(arr)-1):
    arr[i] = arr[i+1]
arr.pop()
print("Array after deletion:")
print(arr)

#Q4

arr= [10,20,30,40,50,60,70,80,90,100]
print("Original array:")
print(arr)

index = int(input("Enter the index (0-9) to update:"))
new_value = int(input("Enter the new value:"))
arr[index]= new_value
print("Update array:")
print(arr)

#Q4

size1 = int(input("Enter the size of the firstarray:"))
arr1=[]
print("Enter the elements of the first array:")
for i in range(size1):
    value = int(input())
    arr1.append(value)

size2 = int(input("Enter the size of the second array:"))
arr2=[]
print("Enter the elements of the second array:")
for i in range(size2):
    value = int(input())
    arr2.append(value)

merged_array=[]

for i in range(size1):
    merged_array.append(arr1[i])
for i in range(size2):
    merged_array.append(arr2[i])
print("Merged array:")
print(merged_array)