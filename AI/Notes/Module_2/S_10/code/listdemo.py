#         0   1   2   3
marks = [ 45, 78, 60, 30]
images = ["img1.jpg","img2.jpg", "img3.jpg"]
print(f"value at postion 0: {marks[0]}")  # output: 45

marks[1] = 70   # [ Lists are mutable ]

for m in marks:
    print(m)
