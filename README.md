# FortiGuard

Desktop three-stage authentication demonstration built with Python and Tkinter.

## Overview
FortiGuard demonstrates account registration, password verification, a locally displayed demo OTP, and a security-question challenge. User records are stored in a local SQLite database.

## Key features
- Password and answer hashing with SHA-256
- Three sequential authentication levels
- SQLite-backed local user records
- Tkinter desktop interface

## Architecture and workflow
```text
┌────┐ → ┌──────────┐ → ┌────────┐ → ┌─────┐ → ┌────────┐
│ UI │   │ SQLite   │   │ Password│   │ OTP │   │ Answer │
└────┘   └──────────┘   └────────┘   └─────┘   └────────┘
```

This is an educational demo, not production authentication: the OTP is displayed in the interface and SHA-256 alone is not suitable for password storage in a real service.

## Tech stack
Python 3, Tkinter, SQLite, hashlib, and secrets.

## Repository structure
app.py contains the desktop application. docs contains the static project page. fortiguard.db is generated locally and ignored by Git.

## Installation and setup
python app.py

Python 3 with Tkinter is the only requirement.

## API reference
This is a local desktop application and has no HTTP API.

## Docker deployment
Not recommended: Tkinter requires a graphical desktop environment. Run it locally instead.

## License
MIT. See LICENSE.
