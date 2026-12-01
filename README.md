
# 🎓 careertech.ai
### AI-Powered Career Recommendation and Personalized Skill Development Platform

## 📌 Project Overview

careertech.ai is an AI-powered career guidance platform designed to help students identify suitable career paths, analyze their technical skills, and develop the skills required for their target careers.

The platform combines machine learning, resume analysis, and personalized skill development features in one application.

## 🎯 Problem Statement

Many students face difficulties in:
- Choosing a suitable career path.
- Understanding the technical skills required for a job.
- Identifying their missing skills.
- Matching their resumes with job descriptions.
- Planning their learning journey.

careertech.ai aims to address these challenges through an integrated career intelligence platform.

## ✨ Key Features

### 1. Career Recommendation
- Recommends suitable career options based on student-related features.
- Uses the K-Nearest Neighbors (KNN) algorithm.

### 2. Job Description Matching
- Upload resumes in PDF format.
- Extracts text from resumes.
- Identifies relevant technical skills.
- Compares resumes with job descriptions using TF-IDF and cosine similarity.

### 3. Student Profile Management
- Stores student information.
- Manages education details.
- Stores technical skills and programming languages.
- Maintains career interests.

### 4. Skill Gap Analysis
- Compares existing student skills with career requirements.
- Identifies available and missing skills.
- Calculates skill coverage.

### 5. Learning Roadmap
- Provides a structured learning plan.
- Organizes missing skills into weekly learning activities.

### 6. Course Recommendation
- Provides a dedicated section for course recommendations.

### 7. Progress Tracking
- Provides a dedicated section for monitoring learning progress.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning |
| KNN | Career recommendation |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Resume and job matching |
| MySQL | Database management |
| Pandas | Data processing |
| NumPy | Numerical operations |
| HTML and CSS | UI styling |

## 📂 Project Structure

```text
careertech-ai/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
├── database/
├── dataset/
├── models/
├── notebooks/
├── pages/
├── src/
├── tests/
└── utils/
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/asmithar974-dev/careertech-ai.git
```

### Step 2: Navigate to the project folder

```bash
cd careertech-ai
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure MySQL

Create the required MySQL database and configure your database credentials in a local `.env` file.

Do not upload your `.env` file to GitHub.

### Step 7: Run the application

```bash
streamlit run app.py
```

## 🧠 Machine Learning Approach

### Career Recommendation

The platform uses the K-Nearest Neighbors (KNN) algorithm to identify similar career profiles based on numerical features.

### Resume and Job Matching

The platform uses:
- TF-IDF Vectorization
- Cosine Similarity

These techniques help compare resume content with job descriptions.

## 🚀 Future Enhancements

- Generative AI-based career guidance.
- Real-time job market integration.
- Improved personalized course recommendations.
- Persistent learning progress tracking.
- Advanced career recommendation models.

## 👩‍💻 Developer

**R. Asmitha**

B.Tech – Artificial Intelligence and Data Science

Interested in Artificial Intelligence, Machine Learning, and Python Development.

GitHub: https://github.com/asmithar974-dev

LinkedIn: https://www.linkedin.com/in/asmitha-r-351933356

## 📄 License

This project is developed for educational and portfolio purposes.
