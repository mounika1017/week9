with open("college.txt", "w") as file:
    file.write("Hello\n")
    file.writelines(["mvgr\n", " :)\n"])
with open("college.txt", "r") as file:
    print(file.read())
    file.seek(0)
    print(file.readline())
    file.seek(0)
    print(file.readlines())
