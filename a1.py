numberLargest = int(input("Enter Largest number : "))
numberSmallest = int(input("Enter Smallest number : "))

while(numberLargest):
  numberStore = numberSmallest
  numberSmallest = numberLargest*numberSmallest
  numberLargest = numberStore
 
print("LCM is : ",numberSmallest)
