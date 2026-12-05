# LaunchReachAI

LaunchReachAI is a startup discovery and personalized cold-email outreach platform designed to help students identify relevant Indian startups and connect with their founders.

## Features

- Resume upload (PDF)
- Automatic skill extraction from resumes
- Indian startup and founder database
- Skill-based startup matching
- Match score calculation
- Personalized cold-email generation
- Email editing and copying
- Outreach activity tracking

## Technology Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- PyMuPDF

## Project Structure

```text
LaunchReachAI/
│
├── app.py
├── database.py
├── requirements.txt
├── data/
│   └── startups.csv
├── templates/
├── static/
│   └── css/
└── uploads/
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

2. Open the project folder:

```bash
cd LaunchReachAI
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:5000
```

## Matching Method

The application extracts skills from an uploaded resume and compares them with the skills listed in the startup database. It calculates a skill-overlap score and displays relevant startups.

## Email Generation

The application generates personalized cold-email drafts using founder and company information. Users can review, edit, and copy the generated email.

Emails are not automatically sent to real founders.

## Outreach Tracking

The application records generated email drafts and displays them in the tracking dashboard. It does not currently track actual email delivery, opens, or replies.

## Data Sources

Startup and founder information is maintained in a sample database. Source links are provided with records wherever available. Some required skills are illustrative estimates and should not be treated as verified job requirements.

## Limitations

- The current database contains a limited number of sample records.
- Founder email addresses are not available for all records.
- Matching is based on keyword overlap.
- Email generation uses a rule-based template.
- Actual email sending and delivery tracking are not implemented.

## Future Improvements

- Expand the verified startup database.
- Improve skill and industry matching.
- Integrate email verification services.
- Add secure email sending functionality.
- Introduce advanced AI-based personalization.

## Author

Developed as a startup discovery and cold-email outreach project.