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

MINIMUM_NUMBER_OF_WORDS      = 6
DEFAULT_PASSPHRASE_FILE_NAME = 'eff_large_wordlist.txt'

class PassphraseGenerator:
    '''Contains logic to generate passphrase.'''

    def __init__(self,
                 passphraseFilePath = DEFAULT_PASSPHRASE_FILE_NAME,
                 numberOfWords = MINIMUM_NUMBER_OF_WORDS):
        self.numberOfWords = numberOfWords
        self.passphraseFile = passphraseFile

    def generatePassphrase(self,
                           passphraseFilePath = DEFAULT_PASSPHRASE_FILE_NAME,
                           numberOfWords = MINIMUM_NUMBER_OF_WORDS):
        '''Generates the passphrase.'''
        self.passphraseFile = passphraseFilePath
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

        self.passphraseLabelStringVar.set(passphrase)
        
        return self.__passphrase
    
    @property
    def numberOfDice(self):
        '''Total number of dice.  This value is set automatically while the passphrase file is being loaded.'''
        return self.__numberOfDice

    @numberOfDice.setter
    def numberOfDice(self, n):
        self.__numberOfDice = n

    @property
    def passphraseFile(self):
        '''The passphrase file.'''
        return self.__passphraseFile

    @passphraseFile.setter
    def passphraseFile(self, filePath):
        with open(filePath, 'r') as passphrase_file:
            EOF = False
            
            line = passphrase_file.readline()
            if line != '':
                line_part = line.split()
                self.numberOfDice = len(line_part[0])
                self.wordList.setdefault(int(line_part[0]), line_part[1])
            else:
                EOF = True

            while not EOF:
                line = passphrase_file.readline()

                if line != '':
                    line_part = line.split()
                    self.wordList.setdefault(int(line_part[0]), line_part[1])
                else:
                    EOF = True
        self.__passphraseFile = file

    @property
    def wordList(self):
        '''The words and dice combinations are stored here in a dictionary after reading from the passphrase file.'''
        return self.__wordList

    @wordList.setter
    def wordList(self, dictionary):
        self.__wordList = dictionary
