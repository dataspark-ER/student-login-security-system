# Northstar Student Login System

A polished Python/Tkinter mini project demonstrating a student sign-in screen, password visibility toggle, input checking, failed-attempt lockout, and privacy-conscious local audit logging.

## Run

```bash
python main.py
```

Python 3.10+ with Tkinter is required. The project uses only the Python standard library.

## Demo account

- Email: `student@example.com`
- Password: `DemoPass!26`

Set `STUDENT_EMAIL`, `STUDENT_PASSWORD`, `STUDENT_NAME`, and `STUDENT_DEPARTMENT` environment variables to customize the local demo account. The defaults above are demo-only and must not be reused as real account credentials.

## Security and privacy choices

- Failed sign-ins are written to `login_events.csv` with a timestamp, entered email, and event type. Passwords are never written to the audit file.
- Five failed attempts pause the sign-in button for 30 seconds.
- The earlier webcam recording behavior was removed. The app does not access a camera or record people.
- This is a learning UI, not a production authentication system. A real service needs server-side authentication, password hashing, secure transport, and protected account storage.
