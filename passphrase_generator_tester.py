'''Passphrase generator backend tester.'''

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

import unittest, generator

class PassphraseGeneratorTester(unittest.TestCase):
    '''Passphrase generator tester class.'''
    def setUp(self):
        self.passphraseGenerator = generator.PassphraseGenerator()

unittest.main()
