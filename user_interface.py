'''
    User interface of Passphrase Generator.
'''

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

import tkinter, math, generator
from tkinter import filedialog

class PassphraseGeneratorUserInterface(tkinter.Tk):
    '''I represent the user interface of Passphrase generator.'''
    
    __appHeight = 170
    __appWidth  = 800

    def __init__(self):
        super().__init__()
        self.passphraseGenerator = generator.PassphraseGenerator()
        self.title('Passphrase generator')
        self.geometry(f'{PassphraseGeneratorUserInterface.getAppWidth()}x{PassphraseGeneratorUserInterface.getAppHeight()}')
        self.numberOfWordsIntVar = tkinter.IntVar(master = self)
        self.passphraseFileNameStringVar = tkinter.StringVar(master = self)
        self.passphraseLabelStringVar = tkinter.StringVar(master = self)
        self.passphraseFileLabel = tkinter.Label(self, text = 'Passphrase file')
        self.passphraseFileNameLabel = tkinter.Label(self, textvariable = self.passphraseFileNameStringVar)
        self.choosePassphraseFileButton = tkinter.Button(
                                                self,
                                                text = 'Choose file',
                                                command = self.changePassphraseFileMethod
                                            )
        self.numberOfWordsLabel = tkinter.Label(self, text = 'Number of words')
        self.numberOfWordsSelector = tkinter.Spinbox(
                                            self,
                                            from_ = generator.PassphraseGenerator.getMinimumNumberOfWords(),
                                            to = math.inf,
                                            textvariable = self.numberOfWordsIntVar,
                                            wrap = False
                                    )
        self.passphraseLabel = tkinter.Label(self, textvariable = self.passphraseLabelStringVar)
        self.generatePassphraseButton = tkinter.Button(
                                            self,
                                            text = 'Generate passphrase',
                                            command = self.generatePassphraseMethod
                                        )
        self.copyButton = tkinter.Button(
                                    self,
                                    text = 'Copy',
                                    command = self.copyPassphraseMethod
                                  )
        self.passphraseFileNameStringVar.set(self.passphraseGenerator.passphraseFile.name)

        # Placing widgets

        # First row
        self.passphraseFileLabel.place(relx = 0, rely = 0, relwidth = 1/3)
        self.passphraseFileNameLabel.place(relx = 1/3, rely = 0, relwidth = 1/3)
        self.choosePassphraseFileButton.place(relx = 2/3, rely = 0, relwidth = 1/3)

        # Second row
        self.numberOfWordsLabel.place(relx = 0, rely = 1/5, relwidth = 1/2)
        self.numberOfWordsSelector.place(relx = 1/2, rely = 1/5, relwidth = 1/2)

        # Third row
        self.passphraseLabel.place(relx = 0, rely = 2/5, relwidth = 1)

        # Fourth row
        self.generatePassphraseButton.place(relx = 0, rely = 3/5, relwidth = 1)

        # Fifth row
        self.copyButton.place(relx = 0, rely = 4/5, relwidth = 1)

    @property
    def passphraseGenerator(self):
        '''The actual passphrase generator.'''
        return self.__passphraseGenerator

    @passphraseGenerator.setter
    def passphraseGenerator(self, generator):
        self.__passphraseGenerator = generator

    def run(self):
        '''Runs the app by calling tkinter's mainloop.  Returns self.'''
        self.mainloop()
        return self

    @property
    def numberOfWordsIntVar(self):
        '''Stores number of words.'''
        return self.__numberOfWordsIntVar

    @numberOfWordsIntVar.setter
    def numberOfWordsIntVar(self, intVar):
        self.__numberOfWordsIntVar = intVar

    @property
    def generatePassphraseMethod(self):
        '''This method is used to generate passphrase.'''
        return self.__generatePassphraseMethod

    def __generatePassphraseMethod(self):
        self.passphraseLabelStringVar.set(self.passphraseGenerator.generatePassphrase(
            numberOfWords = self.numberOfWordsIntVar.get()
        ))
        return self
        

    @property
    def passphraseLabelStringVar(self):
        '''A string variable that stores the passphrase.'''
        return self.__passphraseLabelStringVar

    @passphraseLabelStringVar.setter
    def passphraseLabelStringVar(self, string_var):
        self.__passphraseLabelStringVar = string_var

    @property
    def changePassphraseFileMethod(self):
        '''This method changes the passphrase file and loads it.'''
        return self.__changePassphraseFileMethod
    
    def __changePassphraseFileMethod(self):
        self.passphraseGenerator.passphraseFile = filedialog.askopenfilename()
        self.passphraseFileNameStringVar.set(self.passphraseGenerator.passphraseFile.name)
        return self

    @property
    def copyPassphraseMethod(self):
        '''This method is used to copy the passphrase.'''
        return self.__copyPassphraseMethod
    
    def __copyPassphraseMethod(self):
        self.clipboard_clear()
        self.clipboard_append(self.passphraseLabelStringVar.get())
        return self

    @property
    def passphraseFileNameStringVar(self):
        '''Stores the passphrase file name.'''
        return self.__passphraseFileNameStringVar

    @passphraseFileNameStringVar.setter
    def passphraseFileNameStringVar(self, string_variable):
        self.__passphraseFileNameStringVar = string_variable
        
    @property
    def generatePassphraseButton(self):
        '''Generates passphrase on clicking.'''
        return self.__generatePassphraseButton

    @generatePassphraseButton.setter
    def generatePassphraseButton(self, button):
        self.__generatePassphraseButton = button

    @property
    def passphraseFileLabel(self):
        '''Shows "Passphrase file".'''
        return self.__passphraseFileLabel

    @passphraseFileLabel.setter
    def passphraseFileLabel(self, label):
        self.__passphraseFileLabel = label

    @property
    def passphraseFileNameLabel(self):
        '''Shows the passphrase file name.'''
        return self.__passphraseFileNameLabel

    @passphraseFileNameLabel.setter
    def passphraseFileNameLabel(self, label):
        self.__passphraseFileNameLabel = label

    @property
    def choosePassphraseFileButton(self):
        '''Opens the file dialog to choose the passphrase file.'''
        return self.__choosePassphraseFileButton

    @choosePassphraseFileButton.setter
    def choosePassphraseFileButton(self, button):
        self.__choosePassphraseFileButton = button

    @property
    def numberOfWordsLabel(self):
        '''Shows "Number of words".'''
        return self.__numberOfWordsLabel

    @numberOfWordsLabel.setter
    def numberOfWordsLabel(self, label):
        self.__numberOfWordsLabel = label

    @property
    def numberOfWordsSelector(self):
        '''Used to select number of words.'''
        return self.__numberOfWordsSelector

    @numberOfWordsSelector.setter
    def numberOfWordsSelector(self, spinner):
        self.__numberOfWordsSelector = spinner

    @property
    def passphraseLabel(self):
        '''Shows "Passphrase".'''
        return self.__passphraseLabel

    @passphraseLabel.setter
    def passphraseLabel(self, label):
        self.__passphraseLabel = label

    @property
    def copyButton(self):
        '''The copy button.'''
        return self.__copyButton

    @copyButton.setter
    def copyButton(self, button):
        self.__copyButton = button

    @classmethod
    def getAppHeight(cls):
        '''Returns height of the application window.'''
        return cls.__appHeight

    @classmethod
    def getAppWidth(cls):
        '''Returns width of the application window.'''
        return cls.__appWidth

