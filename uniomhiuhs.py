import time
n = 30816158741506532101698510
i = 30816158741506532101698510
funct1length = ""
funct2length = ""
if i == 4: 
    print (i)
    time.sleep (0.1)

if n == 4: 
    print (n)
    time.sleep (0.1)


def function1 (n):
    return n*(n+1)/2

def function2 (i):
    sum = 0
    for i in range (1, i+1):
        sum += i
    return sum

time.sleep (1)
print (function1 (n))
print (function2 (i))

#asymptomatic analysis
#Both functions have different time complexities. Fun1 = 0(1)
#Fun2 = 0(n), which means that fun2 will take longer as the size increases. N could potentially be smaller, but as it grows larger, fun2 will take significantly longer to compute the result.

funct1length = ("O(1)")
funct2length = ("O(")
print ("Function 1 is " + funct1length)
print ("Function 2 is " + funct2length + str (n) + ")")

