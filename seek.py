f = open('college.txt', 'w+')
f.write("python programming language")
f.flush()
f.seek(0)
print(f.read())
f.seek(5)
print("position:",f.tell(),"text:",f.read())
import random



















