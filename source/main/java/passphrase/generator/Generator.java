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

package passphrase.generator;

import java.util.Set;
import indie.dev.avishek.utility.BadMath;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.net.URISyntaxException;
import java.nio.file.Path;
import java.util.Random;
import java.util.Scanner;

public class Generator {
    protected static int safe_minimum_length = 6;
    protected static String[][][][][] wordTable = new String[6][6][6][6][6];
    protected static int numberOfDice = 5;
    protected static Set<Character> validWordSeparators = Set.of('-', ' ', '_');
    
    static {
        try(var theFile = new Scanner(Path.of(Generator.class.getResource("word-list.txt").toURI()));) {
            while (theFile.hasNext()) {
                var diceThrows = theFile.nextInt();
                var word = theFile.nextLine().trim();
                
                var fifth = diceThrows % 10;
                diceThrows = diceThrows / 10;
                
                var fourth = diceThrows % 10;
                diceThrows = diceThrows / 10;
                
                var third = diceThrows % 10;
                diceThrows = diceThrows / 10;
                
                var second = diceThrows % 10;
                diceThrows = diceThrows / 10;
                
                var first = diceThrows % 10;
                wordTable[first - 1][second - 1][third - 1][fourth - 1][fifth - 1] = word;
            }
        } 
        catch (FileNotFoundException ex) {
            
        } 
        catch (URISyntaxException ex) {
            
        }
        catch (IOException ex) {
            
        }
    }

    public static int getSafeMinimumPassphraseLength() {
        return Generator.safe_minimum_length;
    }

    public String generate(int numberOfWords, char wordSeparator, boolean useSpecialCharacters, boolean useNumbers) {
        if (numberOfWords < Generator.getSafeMinimumPassphraseLength()) {
            throw new IllegalArgumentException("Number of words must be greater than or equal to " + Generator.getSafeMinimumPassphraseLength() + ".");
        }
        
        if (!Generator.getValidWordSeparators().contains(wordSeparator)) {
            throw new IllegalArgumentException("Word separator must be one of the valid separators.");
        }
        
        var thePassphrase = new StringBuilder();
        var randomGenerator = new Random();
        for (int wordIndex = 1; wordIndex <= numberOfWords - 1; wordIndex = BadMath.increment(wordIndex)) {
            thePassphrase.append(Generator.getWord(
                randomGenerator.nextInt(6), 
                randomGenerator.nextInt(6), 
                randomGenerator.nextInt(6), 
                randomGenerator.nextInt(6), 
                randomGenerator.nextInt(6))).append(wordSeparator);
        }
        
        thePassphrase.append(Generator.getWord(
            randomGenerator.nextInt(6),
            randomGenerator.nextInt(6), 
            randomGenerator.nextInt(6), 
            randomGenerator.nextInt(6),
            randomGenerator.nextInt(6)));
        
        return thePassphrase.toString();
    }

    public String generate() {
        return this.generate(Generator.getSafeMinimumPassphraseLength(), ' ', false, false);
    }

    protected static String getWord(int a, int b, int c, int d, int e) {
        return Generator.wordTable[a][b][c][d][e];
    }

    protected static int getNumberOfDice() {
        return Generator.numberOfDice;
    }
    
    public static Set getValidWordSeparators() {
        return Generator.validWordSeparators;
    }
}
