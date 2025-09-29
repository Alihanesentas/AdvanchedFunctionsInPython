def my_func():
    n=1
    print('First Number')
    # Generator function contains yield statements
    yield n 
    n+=1
    print('Second Number')
    yield n
    n+=1
    print('Last Number')
    yield n
for number in my_func():
    print(number)
    