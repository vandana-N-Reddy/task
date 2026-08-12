public class Register {
    private String username;
    private String password;
    private String email;
    private String firstName;
    private String lastName;

    public Register() {
        this.username = "";
        this.password = "";
        this.email = "";
        this.firstName = "";
        this.lastName = "";
    }

    public Register(String username, String password, String email, String firstName, String lastName) {
        this.username = username;
        this.password = password;
        this.email = email;
        this.firstName = firstName;
        this.lastName = lastName;
    }

    public boolean validateRegistration() {
        if (username.isEmpty() || password.isEmpty() || email.isEmpty()) {
            return false;
        }
        return isValidEmail(email);
    }

    private boolean isValidEmail(String email) {
        return email.contains("@") && email.contains(".");
    }

    public boolean register() {
        if (validateRegistration()) {
            // Save user to database
            return true;
        }
        return false;
    }

    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }
}
