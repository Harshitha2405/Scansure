from flask import Flask, render_template, request, redirect, url_for, flash
import pytesseract
import os

app = Flask(__name__)
app.secret_key = "secret_key"

# Route for homepage
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get form data (user input from webpage)
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        course = request.form["course"]
        dob = request.form["dob"]
        father_name = request.form["father_name"]
        mother_name = request.form["mother_name"]
        parent_no = request.form["parent_no"]
        aadhaar_no = request.form["aadhaar_no"]
        

        # User details to verify
        user_details = {
            "Name": name,
            "Roll No": roll_no,
            "Course": course,
            "Date of Birth": dob,
            "Father's Name": father_name,
            "Mother's Name": mother_name,
            "Parent's Contact No": parent_no,
            "Aadhaar Number": aadhaar_no
        

        }

        # Check if the image was uploaded
        if 'image' not in request.files:
            flash("No file uploaded!")
            return redirect(request.url)
        
        file = request.files['image']

        if file.filename == '':
            flash("No selected file!")
            return redirect(request.url)

        # Save the file to a folder
        if file and file.filename.endswith(('.png', '.jpg', '.jpeg')):
            image_path = os.path.join("uploads", file.filename)
            file.save(image_path)

            # Extract text from the image
            extracted_text = pytesseract.image_to_string(image_path)
            flash(f"Extracted text: {extracted_text}")

            # Verification process
            verified = True
            mismatches = []

            for key, value in user_details.items():
                if value not in extracted_text:
                    mismatches.append(f"{key}: {value}")
                    verified = False

            if verified:
                flash("VERIFIED! All details matched.")
            else:
                flash(f"Verification failed. Mismatched details: {', '.join(mismatches)}")

            return redirect(request.url)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)