\# User Login + Profile Viewer



A simple web application built with Python (Flask) that includes user authentication and a profile page.



\## Tech Stack

\- Backend: Python + Flask

\- Frontend: HTML + CSS

\- Storage: In-memory (no database required)

\- Sessions: Flask session (cookie-based)



\## Project Structure
login\_app/

├── app.py

├── README.md

├── templates/

│   ├── login.html

│   └── profile.html

└── static/

└── style.css


## How to Run



\### 1. Install Flask



pip install flask



\### 2. Run the app



python app.py



\### 3. Open browser



\## Test Credentials

| Username | Password |

|----------|----------|

| rachana  | 1234     |

| admin    | admin123 |



\## Features

\- Login form with username and password

\- Invalid credentials show a clear error message

\- Profile page shows username, email and login status

\- Profile page is protected — only accessible when logged in

\- Logout button clears the session

\- Session persists across requests using Flask cookies

