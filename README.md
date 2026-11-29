
# 🎓 PlacementPro – Placement Prediction System

PlacementPro is a Machine Learning-based web application that predicts a student's placement likelihood based on academic performance, technical skills, and other placement-related factors.

The project aims to help students understand their placement readiness and identify areas where they can improve.

## 🚀 Features

- User Registration and Login
- Student Dashboard
- Academic Details Management
- Machine Learning-based Placement Prediction
- Prediction History
- Student Profile
- Skills Visualization using Charts
- Placement Improvement Suggestions
- MySQL Database Integration

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- Chart.js

### Backend
- Python
- Flask

### Machine Learning
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- Joblib

### Database
- MySQL

## 🤖 Machine Learning Model

PlacementPro uses a Random Forest Classifier trained on a synthetic student placement dataset.

The model considers 10 features:

1. CGPA
2. Number of Internships
3. Number of Projects
4. Backlogs
5. Coding Skills
6. DSA Score
7. Aptitude Score
8. Communication Skills
9. Machine Learning Knowledge
10. System Design Knowledge

**Note:** The model provides an estimated placement prediction, not a guarantee of actual placement. Its training dataset contains synthetic records, so predictions should be treated as educational estimates.

## 📂 Project Structure

```text
Placement Prediction System/
│
├── app.py
├── train_model.py
├── placement_model.pkl
├── student_placement_synthetic.csv
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── academic_details.html
│   └── profile.html
│
└── static/
    └── css/
        └── style.css
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/abhibhagat152005-alt/PlacementPro.git
```

### 2. Open the project folder

```bash
cd PlacementPro
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
FLASK_SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=placement_prediction
```

Use your own local MySQL configuration. Never upload `.env` to GitHub.

### 7. Create the MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE placement_prediction;
```

Create the required tables using the database schema configured for this project.

### 8. Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5001
```

## 📊 Dataset

The project uses a synthetic Student Placement Prediction Dataset.

Dataset source:

https://www.kaggle.com/datasets/suhanigupta04/student-placement-prediction-dataset

## 🔮 Future Improvements

- Improve model performance and evaluation.
- Add secure password hashing.
- Add placement probability and explainable predictions.
- Deploy the application online.
- Improve mobile responsiveness.
- Add an admin dashboard.

## 👨‍💻 Author

**Abhishek Bhagat**

B.Tech – Artificial Intelligence and Machine Learning

## 📄 License

The dataset is available under CC0 Public Domain according to its Kaggle listing. The project's source-code license has not yet been specified.
