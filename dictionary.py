
from random import shuffle
from typing import Sequence
from datetime import datetime

class Word:
    def __init__(self, id: int, 
                        word: str, 
                        definition: str, 
                        type: str, 
                        comment: str = '', 
                        web_link: str = '', 
                        created_at: datetime=None):
        # note: do not change the order of arguments in __init__
        #       otherwise it will be problem when retrieving record
        #       from database.
        self.id = id
        self.word = word
        self.definition = definition
        self.type = type
        self.comment = comment
        self.web_link = web_link
        self.created_at = created_at

class Dictionary:
    types: list = ['W-Fragen', 'Noun', 'Pronoun', 'Adjective',
                    'Verb', 'Verb (Regular)', 'Verb (Irregular)', 'Averb',  
                    'Prepositions', 'Article', 'Phrase']

    def __init__(self, collection: Sequence[Word]):
        shuffle(collection)
        self.index = 0
        self.collection = collection
        self.len_collection = len(self.collection)
    
    def next(self):
        self.index = (self.index + 1) % self.len_collection
        word = self.collection[self.index]
        return word

    def previous(self):
        self.index = (self.index - 1) % self.len_collection
        return self.collection[self.index]
    
class DictionaryIterator:
    types: list = ['', 'Phrase', 'W-Fragen', 'Noun',
                    'Verb', 'Verb (Regular)', 
                    'Verb (Irregular)', 'Adjective', 
                    'Pronoun', 'Article', 'Alphabatically']

    def __init__(self, collection: Sequence[Word]):
        shuffle(collection)
        self.collection = collection
        self.len_collection = len(self.collection)
        
    def __iter__(self):
        self._index = 0
        return self

    def __next__(self) -> Word:
        if self._index >= self.len_collection:
            self._index = 0
            shuffle(self.collection)
        word: Word = self.collection[self._index]
        self._index += 1
        return word
    

if __name__ == '__main__':
    from database import Database
    db = Database()
    dic  = DictionaryIterator(db.get_all_records())
    step = 0
    dic_itr = dic.__iter__()
    for _ in range(10):
        word = next(dic_itr)
        print(word.word)