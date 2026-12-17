# DevTrack — Java Edition (reconstructed)

This is a Java backend conversion of the reconstructed DevTrack project. It uses Spring Boot, SQLite and the existing HTML/CSS/JavaScript frontend.

## Requirements
- Java 17+
- Maven installed

## Run on macOS
1. Unzip this folder.
2. Open the folder in VS Code.
3. Open Terminal in the project folder.
4. Run:

```bash
mvn spring-boot:run
```

5. Open `http://localhost:8080`

Default login password on first launch: `change-me`. Your login name can be your name.

## Change password
After login, open `http://localhost:8080/change-password.html`. Enter current password, new password (at least 6 characters), and confirm it. Password is stored as SHA-256 hash in SQLite `devtrack.db`.

## Project structure
- `src/main/java/com/devtrack/DevTrackApplication.java` — application entry
- `Db.java` — SQLite database setup
- `ApiController.java` — Java API routes, login, password change, dashboard, language/topic tracking, snippets, sessions, flowcharts
- `src/main/resources/static/` — HTML, CSS, JavaScript frontend

## Notes
This is a reconstructed conversion, not a guaranteed byte-for-byte copy of any prior DevTrack version. The existing frontend is preserved and the backend APIs are implemented in Java. It has not been run in this environment because Maven is unavailable here; please run it locally and report any error for correction.
