def evaluate(marks):
    try:
        marks = int(marks)   # 50
        if marks >= 40:
            return "Pass"
        else:
            return "Fail"
    except:
        return "Invalid input"

data = ["50", "abc", "70"]         # 50, "50",  "abc" letters can not be converted to number   
#                    m
for m in data:
    print(evaluate(m))    # evaluate("50")    evaluate("abc")      evaluate("70")
