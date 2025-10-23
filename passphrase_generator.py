'''Passphrase generator backend.'''

''' Copyright (C) 2025 Avishek Gorai avishekgorai@myyahoo.com

    Passphrase generator is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Passphrase generator is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with Passphrase generator.  If not, see <https://www.gnu.org/licenses/>.
'''

import random, pickle

class PassphraseGenerator:
    '''Contains logic to generate passphrase.'''

    __minimumNumberOfWords  = 6
    __wordListFile = 'eff_large_wordlist.pkl'

    def __init__(self, numberOfWords = None):
        if numberOfWords == None:
            self.numberOfWords = PassphraseGenerator.getMinimumNumberOfWords()
        else:
            self.numberOfWords = numberOfWords
            
        with open(PassphraseGenerator.getWordListFile(), 'rb') as wordListFile:
            self.wordList = pickle.load(wordListFile)
            self.numberOfDice = 5

    @classmethod
    def getMinimumNumberOfWords(cls):
        '''Minimum number of words that is considered safe.'''
        return cls.__minimumNumberOfWords

    @classmethod
    def getWordListFile(cls):
        '''The word list file.'''
        return cls.__wordListFile

    def generatePassphrase(self, numberOfWords = None):
        '''Generates the passphrase.'''

        if numberOfWords != None:
            self.numberOfWords = numberOfWords
            
        return self.passphrase

    @property
    def numberOfWords(self):
        '''Number of words.'''
        return self.__numberOfWords

    @numberOfWords.setter
    def numberOfWords(self, n):
        self.__numberOfWords = n

    @property
    def passphrase(self):
        '''The generated passphrase.'''
        self.__passphrase = ''
        for i in range(self.numberOfWords-1):
            index = 0
            for i in range(self.numberOfDice):
                index = index * 10 + random.randint(1, 6)
            self.__passphrase = self.__passphrase + self.wordList.get(index) + ' '

        index = 0
        for i in range(self.numberOfDice):
            index = index * 10 + random.randint(1, 6)
        self.__passphrase = self.__passphrase + self.wordList.get(index)
        
        return self.__passphrase
    
    @property
    def numberOfDice(self):
        '''Total number of dice.'''
        return self.__numberOfDice

    @numberOfDice.setter
    def numberOfDice(self, n):
        self.__numberOfDice = n

    @property
    def wordList(self):
        '''The words and dice combinations are stored here in a dictionary after reading from the passphrase file.'''
        return self.__wordList

    @wordList.setter
    def wordList(self, value):
        self.__wordList = value

class InvalidPassphraseFileError(Exception):
    '''Passphrase file format is invalid.'''

    def __init__(self, passphraseFileName):
        self.passphraseFileName = passphraseFileName

    
        
