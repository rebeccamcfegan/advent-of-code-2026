with open("input2.txt", "r", encoding="UTF-8") as file:
    program = file.read()

#translating the 6 colors into positions 1-6
numlist = []
for letter in program:
    if letter == "r":
        numlist.append(1)
    elif letter == "o":
        numlist.append(2)
    elif letter == "y":
        numlist.append(3)
    elif letter == "g":
        numlist.append(4)
    elif letter == "b":
        numlist.append(5)
    elif letter == "v":
        numlist.append(6)



numlist_start = numlist
numlist_start.insert(0, 1) #inserting 1 at the beginning because it's the starting position
dist = 0 #distance travelled
for i in range(len(numlist)-1):
    count = numlist_start[i+1] - numlist_start[i]
    if count > 0:
        dist += count
    else:
        dist += count + 6
print(dist)


#part two
#sorting the list like 1,6,5,4,3,2 (r,v,b,g,y,o)
noredlist = []
redlist = []
for color in numlist:
    if color == 1:
        redlist.append(color)
    else:
        noredlist.append(color)

noredlist.sort(reverse=True)
ordered = redlist + noredlist

ordered_start = ordered
ordered_start.insert(0, 1) #inserting 1 at the beginning because it's the starting position
dist = 0 #distance travelled
for i in range(len(numlist)-1):
    count = ordered_start[i+1] - ordered_start[i]
    if count > 0:
        dist += count
    else:
        dist += count + 6
print(dist)

