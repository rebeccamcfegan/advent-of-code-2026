with open("input3.txt", "r", encoding="UTF-8") as file:
    lines = file.read().splitlines()

matrix = []
for i in range(len(lines)):
    charlist = []
    for char in lines[i]:
        charlist.append(char)
    matrix.append(charlist)

squares = 0
rows = len(matrix)
cols = len(matrix[0])

#part one
for row in range(rows):
    for column in range(cols):
        if matrix[row][column] == "#":
            max_row = len(matrix)-row
            max_col = len(matrix[row])-column
   
            for x in range(1,min(max_row, max_col)):
                if (row + x) > len(matrix) or (column + x) > len(matrix[row]):
                    continue
                else: 
                    if matrix[row][column+x] == "#" and matrix[row+x][column] == "#" and matrix[row+x][column+x] == "#":
                        squares += 1
                    else:
                        continue
        else:
            continue
print(squares)

#part two
rotated_squares = 0
for row in range(rows):
    for column in range(cols):
        if matrix[row][column] == "#":
            max_row = len(matrix)-row
            max_col = len(matrix[row])-column

            for y in range(1,max_row):
                for x in range(1,max_col):
                    if (row+y+x) >= rows or (column-y) < 0 or (column+x-y) > cols:
                        continue
                    else:
                        if matrix[row+y][column+x] == "#" and matrix[row+y+x][column+x-y] == "#" and matrix[row+x][column-y] == "#":
                            rotated_squares += 1
                        else:
                            continue

        else:
            continue

print(squares+rotated_squares)