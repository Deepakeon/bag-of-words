from utils import read_song_from_file, tokenize


class BagOfWords:
    
    def __init__(self):
        self.vocabulary: dict[str, int] = {}

    def fit(self, docs: list[str]):
        self.vocabulary = {}
        unique_words = set()
        
        for word in docs:
            unique_words.update(tokenize(word))
        
        for idx, word in enumerate(sorted(unique_words)):
            self.vocabulary[word] = idx
            
        return self
                    
    def transform(self, docs: list[str]) -> list[list[int]]:
        vectors: list[list[int]] = []
        
        for doc in docs:
            word_vector = [0] * len(self.vocabulary)
            
            for word in tokenize(doc):
                if word in self.vocabulary:
                    word_vector[self.vocabulary[word]] += 1
            
            vectors.append(word_vector)
        
        return vectors

    def fit_transform(self, docs: list[str]) -> list[list[int]]:
        return self.fit(docs).transform(docs)
    
if __name__=="__main__":
    
    docs = read_song_from_file("staying-alive_bee-gees")

    bow = BagOfWords()
    bow.fit(docs)
    
    print(bow.transform(["I've been kicked around since I was born"]))
    
    
    