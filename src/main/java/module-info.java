module indie.avishekThree {
    requires javafx.controls;
    requires javafx.fxml;

    opens indie.avishekThree to javafx.fxml;
    exports indie.avishekThree;
}
