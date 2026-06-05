# AI Resume / Job Match Tracker

An AI-powered job application tool that compares a user's resume against a job description, calculates a match score, identifies matched and missing skills, and helps track saved job applications.

## Screenshot

![AI Resume Job Match Tracker Screenshot](images/app-screenshot.png)

## Features

* Upload and parse PDF resumes
* Paste job descriptions
* Calculate resume-to-job match score
* Detect matched skills
* Detect missing skills
* Save job applications to a local SQLite database
* Track company name, job title, match score, status, and date added
* View job tracker dashboard statistics
* Display match scores in a bar chart
* Filter applications by status
* Download saved applications as a CSV file

## Tech Stack

* Python
* Streamlit
* pdfplumber
* scikit-learn
* pandas
* SQLite

## How It Works

The app extracts text from an uploaded resume PDF using `pdfplumber`. It then compares the resume text with a pasted job description using TF-IDF vectorization and cosine similarity from `scikit-learn`.

The app also checks for common technical skills and separates them into matched skills and missing skills. Saved job applications are stored locally using SQLite.

## Project Structure

```txt
ai-resume-job-tracker/
│
├── app.py
├── database.py
├── matcher.py
├── resume_parser.py
├── requirements.txt
├── README.md
└── job_tracker.db
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/ai-resume-job-tracker.git
```

Go into the project folder:

```bash
cd ai-resume-job-tracker
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

Run the app:

```bash
py -m streamlit run app.py
```

## Application Status Options

The tracker supports the following job application statuses:

* Interested
* Applied
* Interviewing
* Rejected
* Offer

## Future Improvements

* Add AI-generated resume improvement suggestions
* Add keyword recommendations for each job description
* Add user login system
* Add PostgreSQL database support
* Deploy the app online
* Add resume bullet point rewriting
* Add job description history
* Add duplicate job detection




