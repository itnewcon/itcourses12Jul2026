text = "Artificial Intelligence"
print(len(text))  # 23

#convert case
text = "AI Learning"
print( text.upper() )
print( text.lower() )

#Splitting text
sentence = "AI is the future"
words = sentence.split()
print(words)
print(words[3])

# Replace text
msg = "I love Java"
print(msg.replace("Java", "Python"))

# String Indexing and Slicing
text = "Python"
print(text[0])  # P
print(text[0:3]) # Pyt  [3rd postion is excluded ]
print(text[1:4]) # yth  [4th postion is excluded ]
