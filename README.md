# 🎓 PlacementPro – Placement Prediction System

PlacementPro is a Machine Learning-based web application that estimates a student's placement likelihood using academic performance, technical skills, and other placement-related factors.

The goal is to help students evaluate their placement readiness, understand their strengths, and identify areas that need improvement.

## 🚀 Features

- User Registration and Login
- Secure Password Hashing
- Personalized Student Dashboard
- Academic Details Management
- Machine Learning-based Placement Prediction
- Prediction History Tracking
- Student Profile Management
- Technical Skills Visualization using Chart.js
- Placement Improvement Suggestions
- MySQL Database Integration
- Responsive User Interface

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, Chart.js |
| Backend | Python, Flask |
| Machine Learning | Scikit-learn, Pandas, NumPy |
| ML Algorithm | Random Forest Classifier |
| Model Persistence | Joblib |
| Database | MySQL |
| Version Control | Git, GitHub |

## 🤖 Machine Learning Model

PlacementPro uses a Random Forest Classifier trained on a synthetic student placement dataset.

The model uses 10 input features:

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

**Disclaimer:** The model provides an estimated placement prediction, not a guarantee of actual placement. Since the training dataset contains synthetic records, predictions should be treated as educational estimates.

## 📂 Project Structure

```text
Placement Prediction System/
├── app.py
├── train_model.py
├── placement_model.pkl
├── student_placement_synthetic.csv
├── requirements.txt
├── .gitignore
├── screenshots/
│   ├── home.png
│   ├── dashboard.png
│   └── academic-details.png
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── academic_details.html
│   └── profile.html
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

### 4. Activate the environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project folder:

```env
FLASK_SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=placement_prediction
```

Replace the example values with your own MySQL configuration.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 7. Set up MySQL

Create the database:

```sql
CREATE DATABASE placement_prediction;
```

Create the required `users`, `students`, and `prediction_history` tables using the project's database schema.

### 8. Run the application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5001

## 📊 Dataset

The project uses a synthetic Student Placement Prediction Dataset.

Dataset source:

[Student Placement Prediction Dataset – Kaggle](https://www.kaggle.com/datasets/suhanigupta04/student-placement-prediction-dataset)

## 🔮 Future Improvements

- Improve machine learning model performance.
- Add explainable AI for prediction insights.
- Deploy the application online.
- Improve dashboard analytics.
- Add an administrator dashboard.
- Expand the dataset with real-world placement information.

## 👨‍💻 Author

**Abhishek Bhagat**

B.Tech – Artificial Intelligence and Machine Learning

## 📄 License

The dataset is listed as CC0 Public Domain on Kaggle. A separate license for the project's source code has not yet been specified.

## 📸 Screenshots

### Home Page

![PlacementPro Home Page](screenshots/home.png)

### Student Dashboard

![PlacementPro Dashboard](screenshots/dashboard.png)

### Academic Details

![Academic Details](screenshots/academic-details.png)