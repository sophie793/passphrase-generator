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

import random

class PassphraseGenerator:
    '''Contains logic to generate passphrase.'''

    __minimumNumberOfWords  = 6
    __defaultPassphraseFile = 'eff_large_wordlist.txt'

    def __init__(self,
                 passphraseFilePath = None,
                 numberOfWords = None):
        if numberOfWords == None:
            self.numberOfWords = PassphraseGenerator.getMinimumNumberOfWords()
        else:
            self.numberOfWords = numberOfWords
            
        if passphraseFilePath == None:
            self.passphraseFile = PassphraseGenerator.getDefaultPassphraseFile()
        else:
            self.passphraseFile = passphraseFilePath

    @classmethod
    def getMinimumNumberOfWords(cls):
        return cls.__minimumNumberOfWords

    @classmethod
    def getDefaultPassphraseFile(cls):
        return cls.__defaultPassphraseFile

    def generatePassphrase(self,
                           passphraseFilePath = None,
                           numberOfWords = None):
        '''Generates the passphrase.'''
        if passphraseFilePath != None:
            self.passphraseFile = passphraseFilePath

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
        '''Total number of dice.  This value is set automatically while the passphrase file is being loaded.'''
        return self.__numberOfDice

    @numberOfDice.setter
    def numberOfDice(self, n):
        self.__numberOfDice = n

    @property
    def passphraseFilePath(self):
        '''The passphrase file path.  Setting this also loads file which is converted to the word list.  Raises InvalidPassphraseFile if passphrase file format is invalid.'''
        return self.__passphraseFilePath

    @passphraseFilePath.setter
    def passphraseFilePath(self, filePath):
        with open(filePath, 'r') as passphrase_file:
            EOF_reached = False
            wordList = {}
            line = passphrase_file.readline()

            
            if line != '':
                line_part = line.split()
                numberOfDice = len(line_part[0])
                wordList.setdefault(int(line_part[0]), line_part[1])
            else:
                EOF_reached = True
                
            while not EOF_reached:
                line = passphrase_file.readline()

                if line != '':
                    line_part = line.split()
                    wordList.setdefault(int(line_part[0]), line_part[1])
                else:
                    EOF_reached = True

        self.wordList = wordList
        self.numberOfDice = numberOfDice
        self.__passphraseFilePath = filePath

    @property
    def wordList(self):
        '''The words and dice combinations are stored here in a dictionary after reading from the passphrase file.'''
        return self.__wordList

    @wordList.setter
    def wordList(self, dictionary):
        self.__wordList = dictionary

class InvalidPassphraseFileError(Exception):
    '''Passphrase file format is invalid.'''

    def __init__(self, passphraseFileName):
        self.passphraseFileName = passphraseFileName

    
        
