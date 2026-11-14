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

package indie.avishekThree;

class PassphraseGenerator {
    private static int safe_minimum_length = 6;

    static int getSafeMinimumPassphraseLength() {
        return PassphraseGenerator.safe_minimum_length;
    }

    String generate(int number_of_words, char word_separator, boolean special_characters, boolean numbers) {
        return "A passphrase";
    }

    String generate() {
        return this.generate(PassphraseGenerator.getSafeMinimumPassphraseLength(), '-', true, true);
    }
}
