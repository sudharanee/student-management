from flask import Flask, request
import mysql.connector

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]

        db = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="studentdb"
        )

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO students (name) VALUES (%s)", (name,)
        )
        db.commit()
        db.close()

        return "Student Added Successfully!"

    return """
    <form method="POST">
        Student Name: <input name="name">
        <button type="submit">Submit</button>
    </form>
    """

app.run(host="0.0.0.0", port=5000)
