import random
numbers=random.sample(range(1,101),20)
f = open('college.txt', 'w+')
f.write(str(numbers))
print("written successfully")
f.close()

