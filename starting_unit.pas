UNIT starting_unit;

(* Copyright (C) 2026 Avishek Gorai

   passphrase_generator is free software: you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation, either version 3 of the License, or
   (at your option) any later version.

   passphrase_generator is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with passphrase_generator.  If not, see <https://www.gnu.org/licenses/>.
*)

{$mode objfpc}{$H+}

INTERFACE

    USES
        Classes, SysUtils, Forms, Controls, Graphics, Dialogs, StdCtrls, Spin,
        passphrase_generator_class, clipbrd;

    TYPE

        { TstartingForm }

        TstartingForm = CLASS(TForm)
            copyButton: TButton;
            generateButton: TButton;
            passphraseLabel: TLabel;
            numberOfWordsLabel: TLabel;
            numberOfWordsSelector: TSpinEdit;
            PROCEDURE copyButtonClick(Sender: TObject);
            PROCEDURE generateButtonClick(Sender: TObject);
        STRICT PRIVATE
            passphraseGeneratorApp : PassphraseGenerator;
            aClipboard : Tclipboard;
        PUBLIC
            CONSTRUCTOR create(the_owner : Tcomponent); OVERRIDE;
            DESTRUCTOR destroy; OVERRIDE;
        END;

    VAR
        startingForm: TstartingForm;

IMPLEMENTATION

    {$R *.lfm}

    { TstartingForm }

    PROCEDURE TstartingForm.copyButtonClick(Sender: TObject);

    BEGIN
        aClipboard.asText := passphraseLabel.caption
    END;

    PROCEDURE TstartingForm.generateButtonClick(Sender: TObject);

    BEGIN
        passphraseLabel.caption := passphraseGeneratorApp.generate(numberOfWordsSelector.value)
    END;

    CONSTRUCTOR TstartingForm.create(the_owner : Tcomponent);

    VAR
        natural_height, natural_width : integer;

    BEGIN
        INHERITED;

        natural_height := height DIV 4;
        natural_width := width;
        passphraseGeneratorApp := PassphraseGenerator.create;
        passphraseLabel.caption := passphraseGeneratorApp.generate();
        aClipboard := Tclipboard.create;

        numberOfWordsLabel.height := natural_height;
        numberOfWordsLabel.width := width DIV 4;

        numberOfWordsSelector.height := natural_height;
        numberOfWordsSelector.width := width * 3 DIV 4;
        numberOfWordsSelector.left := width DIV 4;
        numberOfWordsSelector.minValue := minimum_safe_number_of_words;
        numberOfWordsSelector.maxValue := maxint;

        generateButton.height := natural_height;
        generateButton.width := natural_width;
        generateButton.top := height DIV 4;

        passphraseLabel.height := natural_height;
        passphraseLabel.width := natural_width;
        passphraseLabel.top := height DIV 2;

        copyButton.height := natural_height;
        copyButton.width := natural_width;
        copyButton.top := height * 3 DIV 4
    END;

    DESTRUCTOR TstartingForm.destroy;

    BEGIN
        INHERITED destroy;
        passphraseGeneratorApp.destroy;
        aClipboard.destroy
    END;

END.

