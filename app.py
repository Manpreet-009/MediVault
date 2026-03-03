from flask import Flask, render_template, request, redirect, session, send_from_directory, flash
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = "college_secret_key"

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

patients = []

# ---- Landing Page ----
@app.route("/")
def home():
    return render_template("index.html")

# ---- Emergency Access ----
@app.route("/emergency")
def emergency():
    emergency_patients = [{"name": p['name'], "blood": p['blood'], "disease": p['disease'], "age": p['age']} for p in patients]
    return render_template("emergency.html", patients=emergency_patients)

# ---- Login ----
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "1234":
            session["logged_in"] = True
            flash("Logged in successfully!", "success")
            return redirect("/dashboard")
        else:
            flash("Invalid credentials!", "error")
            return redirect("/login")
    return render_template("login.html")

# ---- Dashboard ----
@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect("/login")
    query = request.args.get("query")
    filtered_patients = patients
    if query:
        filtered_patients = [p for p in patients if query.lower() in p['name'].lower() 
                             or query.lower() in p['blood'].lower() 
                             or query.lower() in p['disease'].lower()]
    return render_template("dashboard.html", patients=filtered_patients, query=query)

# ---- Add Patient ----
@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():
    if not session.get("logged_in"):
        return redirect("/login")
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        blood = request.form["blood"]
        disease = request.form["disease"]

        # Document upload
        file = request.files.get("document")
        filename = None
        if file and file.filename != "":
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        patients.append({
            "name": name,
            "age": age,
            "blood": blood,
            "disease": disease,
            "document": filename
        })
        flash("Patient added successfully!", "success")
        return redirect("/dashboard")
    return render_template("add_patient.html")

# ---- Edit Patient ----
@app.route("/edit_patient/<int:index>", methods=["GET","POST"])
def edit_patient(index):
    if not session.get("logged_in"):
        return redirect("/login")
    patient = patients[index]
    if request.method == "POST":
        patient['name'] = request.form['name']
        patient['age'] = request.form['age']
        patient['blood'] = request.form['blood']
        patient['disease'] = request.form['disease']
        flash("Patient updated successfully!", "success")
        return redirect("/dashboard")
    return render_template("edit_patient.html", patient=patient, index=index)

# ---- Delete Patient ----
@app.route("/delete_patient/<int:index>")
def delete_patient(index):
    if not session.get("logged_in"):
        return redirect("/login")
    patients.pop(index)
    flash("Patient deleted successfully!", "success")
    return redirect("/dashboard")

# ---- Patient Profile ----
@app.route("/patient/<int:index>")
def patient_profile(index):
    if not session.get("logged_in"):
        return redirect("/login")
    try:
        patient = patients[index]
        return render_template("patient_profile.html", patient=patient)
    except IndexError:
        flash("Patient not found!", "error")
        return redirect("/dashboard")

# ---- Download Document ----
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# ---- Logout ----
@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)