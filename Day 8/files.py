# with open("./Day 8/myfile.txt") as files:
#     contents = files.read()
#     print(contents)

# with open("./Day 8/myfile.txt", mode="w") as files:
#     files.write("Next Page")

with open("./Day 8/myfile.txt", mode="a") as files:
    files.write("Next Page")
    
