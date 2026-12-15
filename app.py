#to get security_summary with error-free report

from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "<h1>OK</h1>", 200, {"X-Content-Type-Options": "nosniff"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
# import os
# import subprocess
# import sqlite3


# def run(args):
#     return subprocess.run(args, shell=False, check=True)


# def query(conn, user):
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM users WHERE name = ?", (user,))
#     return cur.fetchall()


# def get_password():
#     return os.environ.get("APP_PASSWORD", "")


# if __name__ == "__main__":
#     run(["echo", "hello"])

#to get security_summary with error report 
# import os, subprocess

# password = "SuperSecret123"

# def run(cmd):
#     return subprocess.call(cmd, shell=True)

# def query(user):
#     return "SELECT * FROM users WHERE name = '%s'" % user