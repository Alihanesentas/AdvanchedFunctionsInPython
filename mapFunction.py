s = ['1','2','3','4']
res = map(int,s)
print(list(res))
a = [1,2,3,4]
res = list(map(lambda x:x**2,a))

a = [1,2,3,4]
b = [2,5,2,2]
res = map(lambda x,y: x*y,a,b)


fruits = ['apple','banana','cherry']
res = map(str.upper,fruits)
print(list(res))

words = ['apple','banana','cherry']
res = map(lambda x: x[0],words)
res = list(map(lambda x: x[0].upper() + x[1:].lower(),words))
res = list(map(str.capitalize(),words))
print(res)

# Removing whitespaces from strings
s = ['  hello  ','  cons  ', '  world  ','  python  ']
res = list(map(str.strip,s))
res
#Calculate fahrenheit from celcius
celcius = [0,20,30,40,12]
fahrenait = list(map(lambda c:(c*9/5) + 32,celcius))
fahrenait
