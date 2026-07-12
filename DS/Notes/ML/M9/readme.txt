NLP - Natural Language Processing
    it is a field of AI that helps computers understand, read, process, and generate human language

    Human Language -> Computer understanding -> Useful Output

Chatbots    ->  Customer Support bots
    Banking
    E-commerce

    Amazon, Flipkart

Voice Assistants -> Alexa
    Play songs

    computer converts:
        voice to text
        understands meaning
        gives output

    
Translation -> English - Hindi
    English -> Hindi

    Used it:
        Google Translate

    
Sentiment Analysis
    used to detect emotions from reviews/ comments

    This phone is amazing -> Positive
    This service is terrible -> Negative

    Companies use this to analyze:


    Sentiment Analysis -> Positive/ Negative reviews

Spam Detection -> Email Spam Filtering
    email predicts: SPAM
    used in: gmail, outook, yahoo mail

NLP Pipeline
    Raw Text
    ↓
    Text Cleaning
    ↓
    Tokenization
    ↓
    Stopword Removal
    ↓
    Lemmatization / Stemming
    ↓
    Feature Extraction
    ↓
    Machine Learning Model


Raw Text -> Text Cleaning [ playing, played -> play ] -> Tokenization -> 
Stopword Removal [ is, are, it ]
Lemmatization / Stemming -> Feature Extraction -> ML Model

Raw Text: I am     learning NLP today!!!

Raw text is messy
    computers need clean text


Tokenization -> Breaking text into small pieces
    Tokens can be:
        words
        sentences
        characters
    
    Example:    
        I am learning NLP today
                   learn
    ["I", "am", "learning", "NLP", "today"]

    from nltk.tokenize import word_tokenize

    text = "I am learning NLP today"
    tokens = word_tokenize(text)
    print(tokens)

    e.g. Python is very easy


Stopword Removal
    Common words that don't add meaning
    
    is, am, The, a, an, are, was

    I am learning NLP today
        after processing

    learning NLP today


    from nltk.tokenize import word_tokenize

    text = "I am learning NLP today"
    tokens = word_tokenize(text)
    print(tokens)

    stop_words = set(stopwords.words("english"))
    filtered = [word for word in tokens if word.lower() not in stop_words]
    print(filtered)



What is Lemmatization?

    Converts words to their root dictionary form

    running -> run
    playing -> play
    played  -> play
    studies -> study

    Computer should understand:
        play
        playing
        played
        plays


    i liked the product
    i like the product
    I am liking the product

    Lemmatization converts them to a common form.


        from nltk.stem import WordNetLemmatizer
        lemmatizer = WordNetLemmatizer()
        word = "running"
        result = lemmatizer.lemmatize(word, pos="v")
        print(result)  # run


    What will be the root word of: Studies  -> Study

    What is Stemming ?
        Cuts words agressively
        playing -> play
        running -> runn

        sometimes incorrect

    Lemmatization
        like using an english dictionary
        finds correct root word



    Feature	            Stemming	Lemmatization
    Accuracy	        Low	        High
    Speed	            Fast	    Slower
    Uses Dictionary	    No	        Yes
    Example	running →   runn	    running → run


NLP Project
    I am playing football today

    Tokenization

    Stopword Removal

    Lemmatization

Final Machine Learning Model
    After processing text:
        Spam detection model
        Chatbot model
        Translation model
        Review analysis model

    can make predictions


    Hands-On

    Task 1 : Sentence
        Tokenize
        Remove stopwords
        Find root words


What is NLP ?

What is Tokenization ?

What are Stopwords ?

Difference between Stemming and Lemmatization ?
    Stemming                        Lemmatization
    Fast
    Cuts words
    May produce invalid words



Gmail Spam Detection
    Win money now!!! click here


    NLP steps:
        tokenize words
        remove unnecessary words
        find important keywords
        convert to numbers
        ML model predicts

    OUTPUT:
        SPAM        