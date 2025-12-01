# 🔐 Secure Login System (Python)

A simple command-line secure login system written in Python.

It supports:

- User registration with password confirmation
- Password hashing using SHA-256 + a random salt
- Login with basic account lockout after too many failed attempts
- Storing user data safely in a local `users.json` file

This is a beginner-friendly authentication / cybersecurity style project.

---

## 🚀 How to Run

1. Make sure you have Python 3 installed.
2. Clone or download this repository.
3. In a terminal, go into the project folder and run:

```bash
python3 secure_login_system.py

📘 Example Flow
=======================================
  🔐 Simple Secure Login System (CLI) 
=======================================

Choose an option:
1. Register
2. Login
3. Exit
Enter 1, 2, or 3: 1

🔐 Register New User
Choose a username: mahnoor
Choose a password: ********
Confirm password: ********
✅ User 'mahnoor' registered successfully.

Choose an option:
1. Register
2. Login
3. Exit
Enter 1, 2, or 3: 2

🔑 Login
Username: mahnoor
Password: ********
✅ Welcome back, mahnoor!

🛡 Security Concepts Used
	•	Password hashing – passwords are never stored in plain text.
	•	Salted hashes – each user gets a random salt, which is combined with the password before hashing.
	•	Account lockout – after a few failed attempts, the account is locked for a short period.

This is not meant to be production-ready, but it shows the basics of secure authentication logic.

⸻

📝 Future Improvements
	•	Use a stronger hashing function like bcrypt or argon2
	•	Add password strength checks and feedback
	•	Add user roles (admin, normal user, etc.)
	•	Add a GUI or web version using Flask or Django

⸻

👩🏽‍💻 Author

Mahnoor Rashid
