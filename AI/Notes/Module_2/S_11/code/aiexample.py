with open("reviews.txt","r") as file:
    reviews = file.readlines()

    for r in reviews:
        if "good" in r.lower():
            print("Positive Reviews")
        elif "nice" in r.lower():
            print("Positive Reviews")
        else:
            print("Needs Analysis")    
