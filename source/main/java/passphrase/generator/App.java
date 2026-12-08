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

import java.awt.GridLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.*;

public class App extends JFrame {
    protected JButton generatePassphrase;
    protected JSpinner numberOfWordsField;
    protected JLabel numberOfWordsLabel, passphrase;
    protected JComboBox<Character> separatorSelector;
    protected JCheckBox useSpecialCharacters, useNumbers;
    protected Generator passphraseGenerator;
        
    public App() {
        super("Passphrase Generator");
        this.setPassphraseGenerator(new Generator());
        this.setGeneratePassphrase(new JButton("Generate"));
        this.setNumberOfWordsLabel(new JLabel("Number of words"));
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
        this.setPassphrase(new JLabel());
        this.setUseNumbers(new JCheckBox("Use numbers"));
        this.setUseSpecialCharacters(new JCheckBox("Use special characters"));
        
        this.getUseNumbers().setSelected(false);
        this.getUseSpecialCharacters().setSelected(false);
        
        this.getGeneratePassphrase().addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
               App.this.getPassphrase().setText(
                    App.this.getPassphraseGenerator().generate(
                        (int)App.this.getNumberOfWordsField().getValue(),
                        ' ',
                        App.this.getUseSpecialCharacters().isSelected(),
                        App.this.getUseNumbers().isSelected()
                    )
               );
            }
        });
        this.setLayout(new GridLayout(0, 1));
        var inputPanel = new JPanel();
        inputPanel.setLayout(new GridLayout(1, 0));
        inputPanel.add(this.getNumberOfWordsLabel());
        inputPanel.add(this.getNumberOfWordsField());
        this.add(inputPanel);
        this.add(this.getGeneratePassphrase());
        this.add(this.getPassphrase());
        this.setSize(700, 100);
        this.setVisible(true);
        this.setResizable(false);
        this.getGeneratePassphrase().doClick();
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

    protected JLabel getNumberOfWordsLabel() {
        return numberOfWordsLabel;
    }

    protected App setNumberOfWordsLabel(JLabel numberOfWords) {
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

    protected JComboBox getSeparatorSelector() {
        return separatorSelector;
    }

    protected App setSeparatorSelector(JComboBox<Character> separator) {
        this.separatorSelector = separator;
        return this;
    }

    protected JCheckBox getUseSpecialCharacters() {
        return useSpecialCharacters;
    }

    protected App setUseSpecialCharacters(JCheckBox useSpecialCharacters) {
        this.useSpecialCharacters = useSpecialCharacters;
        return this;
    }

    protected JCheckBox getUseNumbers() {
        return useNumbers;
    }

    protected App setUseNumbers(JCheckBox useNumbers) {
        this.useNumbers = useNumbers;
        return this;
    }

    protected Generator getPassphraseGenerator() {
        return passphraseGenerator;
    }

    protected App setPassphraseGenerator(Generator passphraseGenerator) {
        this.passphraseGenerator = passphraseGenerator;
        return this;
    }
}
