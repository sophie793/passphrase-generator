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

import java.awt.Dimension;
import javax.swing.JFrame;
import javax.swing.SwingUtilities;

public class App extends JFrame {
    protected Dimension theDimension;
    
    public App() {
        super("Passphrase Generator");
        this.setDimension(new Dimension(800, 100));
        this.setSize(this.getDimension());
        this.setVisible(true);
        this.setResizable(false);
        this.setDefaultCloseOperation(App.EXIT_ON_CLOSE);
    }
    
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new App());
    }

    protected Dimension getDimension() {
        return this.theDimension;
    }

    protected App setDimension(Dimension aDimension) {
        this.theDimension = aDimension;
        return this;
    }
}
