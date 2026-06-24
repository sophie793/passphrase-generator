PROGRAM passphrase_generator;

{$mode objfpc}{$H+}

USES
  {$IFDEF UNIX}
  cthreads,
  {$ENDIF}
  {$IFDEF HASAMIGA}
  athreads,
  {$ENDIF}
  Interfaces, // this includes the LCL widgetset
  Forms, starting_unit, passphrase_generator_class
  { you can add units after this };

{$R *.res}

BEGIN
  RequireDerivedFormResource:=True;
    Application.Scaled:=True;
  {$PUSH}{$WARN 5044 OFF}
  Application.MainFormOnTaskbar:=True;
  {$POP}
  Application.Initialize;
  Application.CreateForm(TstartingForm, startingForm);
  Application.Run;
END.

