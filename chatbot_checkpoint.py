

import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
import streamlit as st
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import string


with open('../ww2.txt','r') as file :
    data = file.read().replace('\n','')


sentences = sent_tokenize(data)


stop_words = stopwords.words('english')
lemmatizer = WordNetLemmatizer()



corpus = []


def preprocessing(sentence) :
    words = word_tokenize(sentence)
    words = [ word for word in words if word.lower() not in stop_words and word not in string.punctuation and word.isalpha()]
    words = [lemmatizer.lemmatize(word) for word in words ]
    return words

corpus = [preprocessing(sentence) for sentence in sentences]

#st.write(corpus)



def similarity (query) :
        preprocessed_query = preprocessing(query)

        max_similarity = 0
        relevant_sentence = ''
        for sentence in corpus :
            intersection = set(sentence).intersection(set(preprocessed_query))
            union = set(sentence).union(set(preprocessed_query))
            similarity = len(intersection)/len(union)
            if similarity > max_similarity :
                 max_similarity = similarity
                 relevant_sentence = ' '.join(sentence) #converting a list of words into string separated by a SPACE
                 index = corpus.index(sentence)

        return relevant_sentence,index





def main () :

    st.title('Welcome to chatbot')

    user_query = st.text_input('Enter your prompt')

    if st.button('Ask') :
           relevant_sentence, index = similarity(user_query)
           st.info(sentences[index])


## calling upon the function
if __name__ == '__main__' :
    main()
