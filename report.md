# Candidate Fit Report: Jane Doe

## Candidate Profile

| Field | Status | Value | Evidence | Source Section |
| :--- | :--- | :--- | :--- | :--- |
| **FULL-NAME** | `FOUND` | Jane Doe | *"Jane Doe"* | UNMAPPED |
| **EMAIL** | `FOUND` | jane.doe@example.com | *"Email: jane.doe@example.com | Phone: 555-0199 | Location: San Francisco, CA"* | UNMAPPED |
| **PHONE** | `FOUND` | 555-0199 | *"Email: jane.doe@example.com | Phone: 555-0199 | Location: San Francisco, CA"* | UNMAPPED |
| **LINKEDIN** | `FOUND` | https://linkedin.com/in/janedoe | *"LinkedIn: https://linkedin.com/in/janedoe"* | UNMAPPED |
| **HIGHEST-DEGREE** | `FOUND` | Master's degree (Grad: 2022) | *"M.S. in Computer Science - Stanford University (Graduation: 2022)"* | EDUCATION |
| **RECENT-JOB** | `FOUND` | Software Engineer - TechCorp Inc. (2022 - Present) | *"Software Engineer - TechCorp Inc. (2022 - Present)"* | EXPERIENCE |
| **LOCATION** | `FOUND` | San Francisco, CA | *"Email: jane.doe@example.com | Phone: 555-0199 | Location: San Francisco, CA"* | UNMAPPED |
| **SKILLS-LIST** | `FOUND` | Languages: Python, Javascript, SQL, Go, Frameworks & Tools: React, FastAPI, Docker, Git | *"=== Skills ===  Languages: Python, Javascript, SQL, Go Frameworks & Tools: React, FastAPI, Docker..."* | SKILLS |
| **CERTIFICATIONS-LIST** | `FOUND` | AWS Certified Solutions Architect (2023), Certified ScrumMaster (CSM) (2022) | *"=== Certifications ===  AWS Certified Solutions Architect (2023) Certified ScrumMaster (CSM) (2022)"* | CERTIFICATIONS |
| **PROJECTS-LIST** | `FOUND` | TaskFlow Manager (Personal Project) (2023), Built a collaborative task manager with real-time updates using React, Go, and PostgreSQL. Implemented JWT authentication and Dockerized the entire application. | *"=== Projects ===  TaskFlow Manager (Personal Project) (2023) Built a collaborative task manager w..."* | PROJECTS |

## Job Description Fit Score

| Job Requirement | Match Status | Explanation | Evidence Reference | Confidence |
| :--- | :--- | :--- | :--- | :--- |
| Academic degree in Computer Science or related field | 🟢 MATCHED | Matched keyword 'degree' in candidate's HIGHEST-DEGREE: "Master's degree (Grad: 2022)". | `HIGHEST-DEGREE` | `high` |
| Professional experience in software development | 🔴 MISSING | Keyword 'experience' was not found in candidate's RECENT-JOB. | `RECENT-JOB` | `medium` |
| Database design and SQL queries (Postgres/MySQL) | 🟢 MATCHED | Matched keyword 'sql' in candidate's SKILLS-LIST: "Languages: Python, Javascript, SQL, Go, Frameworks & Tools: React, FastAPI, Docker, Git". | `SKILLS-LIST` | `high` |
| Experience building web interfaces with React | 🟢 MATCHED | Matched keyword 'react' in candidate's SKILLS-LIST: "Languages: Python, Javascript, SQL, Go, Frameworks & Tools: React, FastAPI, Docker, Git". | `SKILLS-LIST` | `high` |
| Proficiency in Python programming language | 🟢 MATCHED | Matched keyword 'python' in candidate's SKILLS-LIST: "Languages: Python, Javascript, SQL, Go, Frameworks & Tools: React, FastAPI, Docker, Git". | `SKILLS-LIST` | `high` |

**Summary Match Score**: **4/5** requirements matched (80.0%)
