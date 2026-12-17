
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class LoginController {

    @PostMapping("/login")
    public Map<String, String> login(
            @RequestBody Map<String, String> user) {

        String username = user.get("username");
        String password = user.get("password");

        if ("rahul".equals(username)
                && "java123".equals(password)) {

            return Map.of(
                "message", "Login Successful!"
            );
        }

        return Map.of(
            "message", "Invalid Username or Password"
        );
    }
}
