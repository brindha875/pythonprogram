N = int(input("enter the size of the array:"))
evencount =0
oddcount =0
number = []
print("Enter the number")
number = [int(input())for i in range(N)]
for num in number:
    if num% 2 ==0:
        evencount+= 1
    else:
        oddcount+= 1
print("Even number count:", evencount)
print("Odd number count:", oddcount)
