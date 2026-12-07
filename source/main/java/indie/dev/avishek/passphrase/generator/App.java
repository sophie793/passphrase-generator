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

package indie.dev.avishek.passphrase.generator;

import java.awt.GridBagLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JSpinner;
import javax.swing.SpinnerNumberModel;
import javax.swing.SwingUtilities;

public class App extends JFrame {
    protected JButton generatePassphrase;
    protected JSpinner numberOfWordsField;
    protected JLabel numberOfWordsLabel, passphrase;
        
    public App() {
        super("Passphrase Generator");
        this.setGeneratePassphrase(new JButton("Generate"));
        this.setNumberOfWords(new JLabel("Number of words"));
        this.setNumberOfWordsField(
            new JSpinner(
                new SpinnerNumberModel(
                    Generator.getSafeMinimumPassphraseLength(),
                    Generator.getSafeMinimumPassphraseLength(),
                    Integer.MAX_VALUE,
                    1
                )
            )
        );
        
        this.getGeneratePassphrase().addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
               
            }
        });
        this.setLayout(new GridBagLayout());
        this.add(this.getNumberOfWords());
        this.add(this.getNumberOfWordsField());
        this.add(this.getGeneratePassphrase());
        this.setSize(500, 200);
        this.setVisible(true);
        this.setResizable(false);
        this.setDefaultCloseOperation(App.EXIT_ON_CLOSE);
    }
    
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new App());
    }

    protected JButton getGeneratePassphrase() {
        return generatePassphrase;
    }

    protected App setGeneratePassphrase(JButton generatePassphrase) {
        this.generatePassphrase = generatePassphrase;
        return this;
    }

    protected JSpinner getNumberOfWordsField() {
        return numberOfWordsField;
    }

    protected void setNumberOfWordsField(JSpinner numberOfWordsField) {
        this.numberOfWordsField = numberOfWordsField;
    }

    protected JLabel getNumberOfWords() {
        return numberOfWordsLabel;
    }

    protected App setNumberOfWords(JLabel numberOfWords) {
        this.numberOfWordsLabel = numberOfWords;
        return this;
    }

    protected JLabel getPassphrase() {
        return passphrase;
    }

    protected App setPassphrase(JLabel passphrase) {
        this.passphrase = passphrase;
        return this;
    }
}
