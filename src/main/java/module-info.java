module avishek.gorai {
    requires javafx.controls;
    requires javafx.fxml;

    opens avishek.gorai to javafx.fxml;
    exports avishek.gorai;
}
