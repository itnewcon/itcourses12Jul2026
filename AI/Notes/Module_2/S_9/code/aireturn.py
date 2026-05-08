def predict(score):
    if score >= 40:
        return "Pass"
    else:
        return "Fail"
    
ans = predict(30)
print(ans)    