# Northstar Student Login System

A polished Python/Tkinter mini project demonstrating the original student sign-in flow and show/hide password checkbox with a redesigned interface.

## Run

```bash
python main.py
```

Python 3.10+ with Tkinter is required. The project uses only the Python standard library.

## Local account settings

The local `.env` file can set the email, password, student name, and department. It is ignored by Git so personal credentials are not uploaded. If `.env` is absent, the app uses a fake demo account: `student@example.com` / `DemoPass!26`.

Environment variables `STUDENT_EMAIL`, `STUDENT_PASSWORD`, `STUDENT_NAME`, and `STUDENT_DEPARTMENT` override `.env` settings.

## Security and privacy choices

- Failed sign-ins are written locally to `login_events.csv` with a timestamp and entered email. Passwords are never written to the audit file.
- The app does not access a camera or record people. Covert camera capture is not included.
- This is a learning UI, not a production authentication system. A real service needs server-side authentication, password hashing, secure transport, and protected account storage.
