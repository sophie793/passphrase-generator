/* Copyright (C) 2026 Avishek Gorai <avishek3@myyahoo.com>
 *
 * passphrase_generator is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * passphrase_generator is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with passphrase_generator.  If not, see <https://www.gnu.org/licenses/>.
 */

package indie.dev.avishek;

import java.util.Set;

public class PassphraseGenerator {
    protected static int safe_minimum_length = 6;
    protected static String[][][][][] wordTable;
    protected static int numberOfDice = 5;

    public static int getSafeMinimumPassphraseLength() {
        return PassphraseGenerator.safe_minimum_length;
    }

    public String generate(int numberOfWords, char wordSeparator, boolean useSpecialCharacters, boolean useNumbers) {
        var validWordSeparators = Set.<Character>of('-', ' ', '_');
        if (numberOfWords < PassphraseGenerator.getSafeMinimumPassphraseLength()) {
            throw new IllegalArgumentException("Number of words must be greater than or equal to " + PassphraseGenerator.getSafeMinimumPassphraseLength() + ".");
        }
        
        if (!validWordSeparators.contains(wordSeparator)) {
            throw new IllegalArgumentException("Word separator must be one of the valid separators.");
        }
        
        return "A passphrase";
    }

    public String generate() {
        return this.generate(PassphraseGenerator.getSafeMinimumPassphraseLength(), '-', true, true);
    }

    protected static String[][][][][] getWordTable() {
        return PassphraseGenerator.wordTable;
    }

    protected static int getNumberOfDice() {
        return PassphraseGenerator.numberOfDice;
    }
}
