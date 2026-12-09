# FortiGuard

A minimal Python/Tkinter implementation of a three-level password system.

1. Register a username, password, and security question.
2. Sign in with the password (level 1).
3. Enter the displayed demo OTP (level 2) and answer the security question (level 3).

## Run

Python 3 with Tkinter is the only requirement:

```bash
python app.py
```

User records are stored locally in `fortiguard.db`, which is generated on first run and ignored by Git.
