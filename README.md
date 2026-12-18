Resume Matcher AI

Project Overview

This project generates synthetic candidate, job posting, and application data using Python.

Features

- Generates 300 synthetic candidates.
- Generates 60 job postings.
- Generates 1,200 application records.
- Uses random seed 42 for reproducibility.
- Saves datasets as CSV files.

Project Structure

resume-matcher-ai/
├── data_gen.py
├── data/
│   ├── candidates.csv
│   ├── jobs.csv
│   └── applications.csv
└── README.md

Requirements

- Python 3
- pandas

How to Run

pip install pandas
python data_gen.py

Testing

The generated candidate dataset was checked for reproducibility using random seed 42.

Dataset counts were verified:

- Candidates: 300
- Jobs: 60
- Applications: 1,200

Note

This project uses synthetic sample data for development and testing. It is not real candidate or recruitment data.
