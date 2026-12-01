# 🚀 careertech.ai – AI-Powered Career Intelligence Platform

### Personalized Career Recommendation & Skill Development Platform

An intelligent web application designed to help students identify suitable career paths, analyze their technical skills, understand skill gaps, match resumes with job descriptions, and plan their learning journey.

The platform combines Machine Learning, Natural Language Processing techniques, Python, Streamlit, and MySQL to support students in making informed career decisions.

**Current Skills → Career Recommendation → Skill Gap Analysis → Learning Roadmap → Career Preparation**

---

## 🌐 Project Links

- **GitHub Repository:** https://github.com/asmithar974-dev/careertech-ai
- **Developer:** R. Asmitha

*Live demo: To be added after deployment.*

---

## 🎯 Objectives

- Recommend suitable career paths based on student skills.
- Analyze technical skills and identify missing skills.
- Compare student skills with career-specific requirements.
- Match resumes against job descriptions.
- Calculate skill coverage and job compatibility.
- Maintain student academic and technical profiles.
- Generate personalized learning roadmaps.
- Support continuous skill development.

---

## ✨ Key Features

### 👤 1. User Registration & Login

- User registration and login.
- Password hashing using bcrypt.
- Authentication and session management.
- Personalized user access.

### 📝 2. Student Profile Management

Students can maintain their personal and academic information.

Profile information includes:

- College Name
- Degree
- Department
- Study Year
- Graduation Year
- Target Career
- Technical Skills
- Programming Languages
- Career Interests
- Education Details

Profile information is stored in MySQL.

### 🧠 3. Machine Learning-Based Career Recommendation

The platform uses the **K-Nearest Neighbors (KNN)** algorithm to recommend suitable career roles based on student skill information.

The recommendation process:

1. Collect student skill information.
2. Process the skill data.
3. Compare skills with career-related data.
4. Apply the trained KNN model.
5. Display suitable career recommendations.

### 📄 4. Resume-Based Job Description Matching

Students can upload their resumes in PDF format and enter a job description.

The system uses:

- PDF text extraction
- Skill extraction
- TF-IDF vectorization
- Cosine similarity

The system provides:

- Extracted resume skills
- Matched skills
- Missing skills
- Skill coverage percentage
- Resume and job-description similarity score

### 📊 5. Skill Gap Analysis

The Skill Gap Analysis module compares the student's existing skills with the required skills for a selected career.

It identifies:

- Available skills
- Matched skills
- Missing skills
- Required career skills
- Skill coverage percentage

Example:

| Skill Category | Skills |
|---|---|
| Existing Skills | Python, SQL, Pandas |
| Missing Skills | Deep Learning, TensorFlow |
| Target Career | AI Engineer |

The analysis helps students understand which technical skills they need to develop.

### 🗺️ 6. Personalized Learning Roadmap

The platform generates a learning roadmap based on the student's existing skills and selected target career.

The roadmap can include:

- Skills to improve
- Missing technical skills
- Weekly learning topics
- Practice activities
- Learning assignments
- Mini-project ideas
- Career-related project suggestions

The objective is to guide students from their current skill level toward their target career.

### 📚 7. Course Recommendation

The platform includes a dedicated course recommendation page as part of the student development workflow.

*Course recommendation functionality should be verified before describing it as fully implemented.*

### 📈 8. Progress Tracking

A dedicated progress tracking page is included in the application structure to support monitoring learning activities.

*Persistent database-based roadmap progress storage is a planned enhancement.*

---

## 🔄 Application Workflow

```text
          USER REGISTRATION
                  ↓
              USER LOGIN
                  ↓
          STUDENT PROFILE
                  ↓
       ENTER TECHNICAL SKILLS
                  ↓
       CAREER RECOMMENDATION
                  ↓
          SKILL GAP ANALYSIS
                  ↓
        RESUME JOB MATCHING
                  ↓
          TARGET CAREER
                  ↓
       PERSONALIZED ROADMAP
                  ↓
         LEARNING ACTIVITIES
                  ↓
          CAREER PREPARATION
```

---

## 🧠 Machine Learning & NLP Techniques

### K-Nearest Neighbors (KNN)

Used for recommending career roles based on skill-related information and the trained career recommendation model.

### TF-IDF (Term Frequency–Inverse Document Frequency)

Used to transform resume and job-description text into numerical feature representations.

### Cosine Similarity

Used to measure the similarity between resume content and job descriptions.

### Skill Matching

Compares extracted student skills with career-specific skill requirements to identify skill gaps.

---

## 🏗️ System Architecture

```text
                  ┌──────────────────────┐
                  │         USER         │
                  └──────────┬───────────┘
                             ↓
                  ┌──────────────────────┐
                  │     STREAMLIT UI     │
                  │                      │
                  │ Registration / Login│
                  │ Student Profile      │
                  │ Career Recommendation│
                  │ Job Matching         │
                  │ Skill Gap Analysis   │
                  │ Learning Roadmap     │
                  │ Progress Tracking    │
                  └──────────┬───────────┘
                             ↓
                  ┌──────────────────────┐
                  │  APPLICATION LOGIC   │
                  └──────────┬───────────┘
                             ↓
              ┌──────────────┴──────────────┐
              ↓                             ↓
      ┌────────────────┐           ┌────────────────┐
      │  ML & NLP       │           │   MySQL        │
      │                │           │   Database     │
      │ KNN            │           │                │
      │ TF-IDF         │           │ User Accounts  │
      │ Cosine Similarity│         │ Student Profiles│
      │ Skill Matching │           │ Profile Data   │
      └────────────────┘           └────────────────┘
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Styling | HTML, CSS |
| Machine Learning | Scikit-learn |
| ML Algorithm | K-Nearest Neighbors |
| NLP Techniques | TF-IDF, Cosine Similarity |
| Data Processing | Pandas, NumPy |
| Database | MySQL |
| Database Connectivity | mysql-connector-python |
| Authentication | bcrypt |
| Resume Processing | PDF Text Extraction |
| Development Tools | VS Code, MySQL Workbench |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
AI-Career-Intelligence-Platform/
│
├── app.py
│
├── pages/
│   ├── 1_Career_Recommendation.py
│   ├── 2_Job_Matching.py
│   ├── 3_Student_Profile.py
│   ├── 4_Skill_Gap_Analysis.py
│   ├── 5_Learning_Roadmap.py
│   ├── 6_Course_Recommendation.py
│   └── 7_Progress_Tracking.py
│
├── src/
│   ├── skill_gap.py
│   ├── job_matcher.py
│   └── resume_parser.py
│
├── utils/
│   ├── auth.py
│   ├── profile.py
│   └── ui.py
│
├── database/
│   └── db.py
│
├── models/
│
├── dataset/
│
├── assets/
│   └── style.css
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: This is the intended overview of the project structure. Update it if your actual folders or filenames differ.*

---

## ⚙️ Installation & Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/asmithar974-dev/careertech-ai.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Career-Intelligence-Platform
```

### 3. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL Database

- Install and start MySQL Server.
- Create the project database.
- Configure the database connection in the project's environment configuration.
- Create the required database tables.
- Keep database credentials private.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

### 7. Create an Account

- Register as a new student.
- Log in using your account.
- Complete your student profile.
- Add your technical skills.
- Explore career recommendations.
- Analyze your skill gaps.
- Upload your resume for job matching.
- Explore your learning roadmap.

---

## 🗄️ Database

The application uses MySQL to store user account and student profile information.

Main database components include:

| Component | Purpose |
|---|---|
| Users | Account and authentication information |
| Student Profiles | Academic and career details |
| Technical Skills | Student skill information |

Additional database tables can be introduced for persistent roadmap and learning progress storage.

---

## 🔐 Security

The project follows basic application security practices:

- Password hashing using bcrypt.
- Database credentials maintained outside public source code.
- Environment-based configuration.
- Login authentication and session management.
- `.env` excluded from Git version control.

Never upload database passwords, API keys, or personal student information to GitHub.

---

## 🔮 Future Enhancements

- AI-powered roadmap generation using an LLM.
- Persistent learning progress tracking.
- Career readiness prediction.
- Advanced skill proficiency analysis.
- Course and certification recommendations.
- Resume-based automatic skill extraction.
- Job-market trend analysis.
- Internship recommendations.
- Real-time job recommendations.
- Interview preparation.
- Career-specific project recommendations.
- Cloud database integration and online deployment.

---

## ⚠️ Limitations

- Career recommendations depend on the available career dataset and skill mappings.
- Resume matching depends on the quality of extracted PDF text.
- Skill gap results depend on the accuracy of user-provided skills.
- Similarity scores are indicative and do not guarantee job selection.
- Roadmap progress persistence requires further database integration.

---

## 🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Test the application.
5. Commit your changes.
6. Push your branch.
7. Create a Pull Request.

---

## 📄 License

This project is developed as an academic and portfolio project.

---

## 👩‍💻 Author

**R. Asmitha**

B.Tech – Artificial Intelligence and Data Science  
K.L.N. College of Engineering, Madurai, Tamil Nadu

**Career Interest:** Artificial Intelligence & Machine Learning

- GitHub: https://github.com/asmithar974-dev
- LinkedIn: https://www.linkedin.com/in/asmitha-r-351933356

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star.

**careertech.ai – Discover Your Career. Identify Your Skill Gaps. Build Your Future.**
