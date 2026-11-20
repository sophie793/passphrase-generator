package indie.avishekThree;

import org.junit.jupiter.api.*;
import org.junit.jupiter.api.Assertions;

class PassphraseGeneratorTest {
    @Test
    void generatesPassphrase() {
        var aPassphraseGenerator = new PassphraseGenerator();
        Assertions.assertEquals("A passphrase", aPassphraseGenerator.generate());
    }
}
