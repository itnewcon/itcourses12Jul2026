students = [
      {"name": "Amit", "marks": 65},
      {"name": "Neha", "marks": 30},
       {"name": "Raj", "marks": 80}
]

for s in students:
    print(s)

# print students who scored more than 40
for s in students:
    if s["marks"] > 40:
        print(s["name"]) 
    
# print pass or fail
#     
for s in students:
    if s["marks"] > 40:
        print(f"{s["name"]} passed ") 
    else:
        print(f"{s["name"]} failed") 
