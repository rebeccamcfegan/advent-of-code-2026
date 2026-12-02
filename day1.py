with open ("input.txt", "r", encoding = "utf-8") as file:
    all_ids = [int(id) for id in file.read().split()]

counter = {}

for id in all_ids:
    if id in counter.keys():
        counter[id] += 1
    else:
        counter[id] = 1

sorted_ids = sorted(counter.items(), key=lambda kv: kv[1])
sorted_dict = {id:count for id, count in sorted_ids}

#part one
top_three = list(sorted_dict.keys())[-3:]

product = 1
for id in top_three:
    product = product * id

print(product)

#part two
bottom_three = list(sorted_dict.keys())[:3]
print(bottom_three)

product_pttwo = 1
for id in bottom_three:
    product_pttwo = product_pttwo * id
print(product_pttwo)