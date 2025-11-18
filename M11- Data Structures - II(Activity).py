num1 = 10 
num2 = 4
print("num1 & num2 are:", num1, num2)
print("num1 | num2 are:", num1 | num2)
print("num1 ^ num2 are:", num1 ^ num2)
print("num1 << num2 are:", num1 << num2)
print("num1 >> num2 are:", num1 >> num2)
print("~num1 are:", ~num1)
print("~num2 are:", ~num2)

def isEvenOdd(n):
  if(n ^ 1 == n + 1 ):
    return True;
  else:
    return False;

def isEvenOdd(n):
  if(n ^ 1 == n + 1 ):
    return True;
  else:
    return False;

number = int(input("Enter your number: "))
if isEvenOdd(number):
  print(number, "is even")

else:
  print(number, "is odd")
  

def numberOfBits(n):
    count = 0
    while (n):
        count += 1
        n >>= 1
    return count

n = int(input("Enter a number: "))
print("Number of bits: ", numberOfBits(n))

def numberOfBits(n):
  ones = 0
  zeroes= 0
  while (n):
      if (n & 1 == 1):
          ones += 1
      else:
          zeroes += 1
      n >>= 1
  print("Number of ones =", ones, "\nNumber of zeroes =", zeroes)

number = int(input("Enter your number: "))
numberOfBits(number)

def setOrNot(number, n):
  # You need to define 'mask' before using it
  mask = 1  # Assuming you want to check if the bit is set or not 
  if (n & mask) == 1 or (n & mask) == 0:  # Corrected comparison and OR operator
    if number & (1 << (n - 1)):
      print("SET")
    else:
      print("NOT SET")
number = int(input("Enter the number: "))
n = int(input("Enter the bit position: "))
setOrdef setOrNot(number, n):
  # You need to define 'mask' before using it
  mask = 1  # Assuming you want to check if the bit is set or not 
  if (n & mask) == 1 or (n & mask) == 0:  # Corrected comparison and OR operator
    if number & (1 << (n - 1)):
      print("SET")
    else:
      print("NOT SET")
number = int(input("Enter the number: "))
n = int(input("Enter the bit position: "))
setOrNot(number, n)Not(number, n)

def  checkIfSame(number1,number2):
  if((number1 ^ number2)!= 0):
    print("numbers are not equal")

  else:
    print("both numbers are equal")

number1 = int(input("Enter first number to compare"))
number2 = int(input("Enter second number to compare"))
checkIfSame(number1,number2)

def OddOccuring(arr):
  res = 0
  for element in arr:
    res = res ^ element
  return res

arr = []
n = int(input("Enter array size:"))
while(n):
  num = int(input("Enter number:"))
  arr.append(num)
  n-=1

print("OddOccuring number is",OddOccuring(arr))

def TwoOdd(arr, size):
  xorof2 = arr[0]
  x = 0
  y = 0
  SetBit = 0
  for i in range(1,size):

    xorof2 = xorof2 ^ arr[i]
  SetBit = xorof2 & ~(xorof2-1)
  for i in range(size):
    if(arr[i]& SetBit):
      x = x ^ arr[i]
    else:
      y = y ^ arr[i]

  print("TwoOdd elements are",x,"&",y)

arr = []
arr_size = int(input("Enter the size of the array"))
for i in range(0,arr_size):
  z = int(input("Enter element"))
  arr.append(z)

print("TwoOdd")

def power2(number):
  if number <= 0:
      return False
  return (number & (number - 1)) == 0

n = int(input("Enter a number: "))
if power2(n):
    print("\nThe number is a power of 2")
else:
    print("\nThe number is not a power of 2")

def computePower(x, y):  
  result = 1
  while y>0:
      if(y%2==0): 
          x=x*x
          y>>=1
      else:
          result = result * x
          y = y - 1
   return result
x = int(input("Enter x for x^y : "))
y = int(input("Enter y for x^y : "))
print("Total : ",(computePower(x, y)))

def swap(a,b):
  a = a^b
  b = a^b
  a = a^b
  print("After swapping: a =",a,"and b =",b)

def swap2(a,b):
  a = (a&b)+(a|b)
  b = a+(~b)+1
  a = a+(~b)+1
  print("After swapping: a =",a,"and b =",b)

swap(10,20)
swap2(10,20)

def divide(ourdividend, ourDivisor):
  sign = (-1 if((ourdividend < 0) ^ (ourDivisor < 0)) else 1);
  ourdividend = abs(ourdividend);
  ourDivisor = abs(ourDivisor);

  quotientNumber = 0
  tempNumber = 0
  for i in range(31, -1, -1):
    if (tempNumber + (ourDivisor << i) <= ourdividend):
      tempNumber += ourDivisor << i
      quotientNumber |= 1 << i
  if sign == -1:
    quotientNumber = -quotientNumber
  return quotientNumber

a = int(input("Enter a for a/b: ""))
b = int(input("Enter b for a/b: ""))
print("Result of", a, "/", b, "is", divide(a, b)")

def printPowerSet(set, set_size):
    power_set_size = 2**set_size
    outer = 0
    inner = 0
    for outer in range(0, power_set_size):
        for inner in range()
  
def flips(num1,num2):
  flip = 0
  while (num1 > 0 or num2 > 0):
   t1 = num1 & 1
   t2 = num2 & 1
   if t1 != t2:
    flip += 1
   num1 >>= 1
   num2 >>= 1
  return flip
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Number of flips needed: ", flips(num1, num2))


