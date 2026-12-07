# write: add a line to the end
with open("notes.txt", "a") as f:
    f.write("Hello\n")
# read: get everything back
with open("notes.txt", "r") as f:
    print(f.read())