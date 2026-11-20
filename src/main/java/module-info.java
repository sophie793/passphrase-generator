module avishek.app {
    requires javafx.controls;
    requires javafx.fxml;

    opens indie.dev.avishek to javafx.fxml;
    exports indie.dev.avishek;
}
