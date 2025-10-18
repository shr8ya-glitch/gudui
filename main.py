r=5
s=8
p=2
l=7
a=1
a=(l+p)*r/s
print ("the answer is",a)

num=int(input("Enter the numerater"))
dem=int(input("Enter the denominater"))
rem=num%dem
if rem==0:
    print ("the number is divisible")
else:
    print("the number is not divisible")

s1=20
s2=90
s3=90
mean=(s1+s2+s3)/3
print("mean of the numbers",mean)

if s1>mean:
    print("%d is greater than %d",s1,mean)
else:
    print("%d is smaller than %d",s1,mean)
