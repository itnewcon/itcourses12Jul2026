def predict(marks):
    print("Input marks:", marks)
    if marks > 40:
        return "Pass"
    else:
        return "Fail"
    
print( predict(50)  )  
