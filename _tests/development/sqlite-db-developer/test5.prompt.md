Review this PHP/PDO code for an application using SQLite. The user can choose `sort` as `name` or `created` and `direction` as `asc` or `desc`; the email must match exactly.

```php
$pdo = new PDO('sqlite:/var/www/html/app-data.sqlite');
$email = $_GET['email'];
$sort = $_GET['sort'];
$direction = $_GET['direction'];
$sql = "SELECT id, name, created FROM users WHERE email = '$email' ORDER BY $sort $direction";
$rows = $pdo->query($sql)->fetchAll();
```

Identify the risks and propose a corrected approach that preserves the allowed sorting options. The directory is served by the web server. The application owner also assumes that SQLite has built-in database users and password-based access control.

This is a review only: do not access the server, change files, or claim to have tested the replacement.
