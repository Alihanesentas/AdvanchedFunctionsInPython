numbers =[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# Function that filter out all
#numbers which are multiple 4
def filter_numbers(num):
    if num % 4 == 0: return True
    else: return False
filtered_numbers = filter(filter_numbers,numbers)
filters = list(filtered_numbers)
print(filters)
        
filtered_numbers = list(filter(lambda x:x%4==0 ,numbers))


# That is same as map function but map function has implement a selected function every itarable object.
# Filter function actually has filter not implementation, a function select a value and filter function work.   