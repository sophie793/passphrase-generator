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
        STRICT PRIVATE
            passphraseGeneratorApp : PassphraseGenerator;
            aClipboard : Tclipboard;
        PUBLISHED
            copyButton: TButton;
            generateButton: TButton;
            passphraseLabel: TLabel;
            numberOfWordsLabel: TLabel;
            numberOfWordsSelector: TSpinEdit;
            PROCEDURE copyButtonClick(Sender: TObject); VIRTUAL;
            PROCEDURE formClose(Sender: TObject; VAR CloseAction: TCloseAction); VIRTUAL;
            PROCEDURE formCreate(Sender: TObject); VIRTUAL;
            PROCEDURE generateButtonClick(Sender: TObject); VIRTUAL;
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

    PROCEDURE TstartingForm.formClose(Sender: TObject; VAR CloseAction: TCloseAction);

    BEGIN
        passphraseGeneratorApp.free;
        aClipboard.free
    END;

    PROCEDURE TstartingForm.formCreate(Sender: TObject);

    VAR
        natural_height, natural_width : integer;

    BEGIN
        natural_height := height DIV 4;
        natural_width := width;
        passphraseGeneratorApp := PassphraseGenerator.create;
        passphraseLabel.caption := passphraseGeneratorApp.generate();
        aClipboard := Tclipboard.create;

        WITH numberOfWordsLabel DO
        BEGIN
            height := natural_height;
            width := self.width DIV 4
        END;

        WITH numberOfWordsSelector DO
        BEGIN
            height := natural_height;
            width := self.width * 3 DIV 4;
            left := self.width DIV 4;
            minValue := minimum_safe_number_of_words;
            maxValue := maxint
        END;

        WITH generateButton DO
        BEGIN
            height := natural_height;
            width := natural_width;
            top := self.height DIV 4
        END;

        WITH passphraseLabel DO
        BEGIN
            height := natural_height;
            width := natural_width;
            top := self.height DIV 2
        END;

        WITH copyButton DO
        BEGIN
            height := natural_height;
            width := natural_width;
            top := self.height * 3 DIV 4
        END
    END;

    PROCEDURE TstartingForm.generateButtonClick(Sender: TObject);

    BEGIN
        passphraseLabel.caption := passphraseGeneratorApp.generate(numberOfWordsSelector.value)
    END;
END.

