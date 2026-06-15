from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "supersecretkey123!"

# In-memory users list
users = {
    "rachana": {"password": "1234", "email": "rachana@gmail.com", "name": "Rachana Boda"},
    "admin":   {"password": "admin123", "email": "admin@gmail.com", "name": "Admin User"},
}

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if username in users and users[username]["password"] == password:
            session.clear()
            session["username"] = username
            session.permanent = True
            return redirect(url_for("profile"))
        else:
            error = "Invalid username or password. Please try again."
    return render_template("login.html", error=error)

@app.route("/profile", methods=["GET"])
def profile():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    user = users[username]
    return render_template("profile.html", username=username, user=user)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)