import pandas as pd
from flask import Flask, render_template, request
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# LOAD DATASET
data = pd.read_csv("Salary Data.csv")

# Clean column names
data.columns = data.columns.str.strip().str.replace(" ", "")

# print("Columns:", data.columns)

# HANDLE MISSING VALUES
# print("Missing values before:\n", data.isnull().sum())
data = data.dropna()
# print("Missing values after:\n", data.isnull().sum())

# DEFINE FIXED MAPPINGS
gender_map = {"Male": 0, "Female": 1}

education_map = {
    "Bachelor's": 0,
    "Master's": 1,
    "PhD": 2
}

job_map = {
    "Software Engineer": 0,
    "Data Analyst": 1,
    "Senior Manager": 2,
    "Sales Associate": 3
}

# APPLY MAPPINGS
data['Gender'] = data['Gender'].map(gender_map)
data['EducationLevel'] = data['EducationLevel'].map(education_map)
data['JobTitle'] = data['JobTitle'].map(job_map)

# Drop any rows that failed mapping
data = data.dropna()

# FEATURES & TARGET
X = data[['Age', 'Gender', 'EducationLevel', 'JobTitle', 'YearsofExperience']]
y = data['Salary']

# TRAIN MODEL (NO PICKLE)
model = LinearRegression()
model.fit(X, y)

# ROUTES
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        age = float(request.form['age'])
        gender = gender_map[request.form['gender']]
        education = education_map[request.form['education']]
        job = job_map[request.form['job']]
        exp = float(request.form['experience'])

        prediction = model.predict([[age, gender, education, job, exp]])

        return render_template(
            'index.html',
            prediction_text=f"Predicted Salary: ₹{round(prediction[0], 2)}"
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction_text=f"Error: {str(e)}"
        )

# RUN APP
if __name__ == "__main__":
    app.run(debug=True)