num1=[5,6,7]
num2=[3,6,4]
answer=map(lambda x,y:x+y,num1,num2)
print("the sum of the two lists is")
print(list(answer))
num3=[7,4,3,2,1]
def square(n):
    return n*n
square1=list(map(square,num3))
print("the square of thee numbers is")
print(square1)