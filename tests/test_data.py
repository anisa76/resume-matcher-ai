
import pandas as pd

def test_dataset_sizes():
    candidates = pd.read_csv("data/candidates.csv")
    jobs = pd.read_csv("data/jobs.csv")
    applications = pd.read_csv("data/applications.csv")

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200

def test_unique_ids():
    candidates = pd.read_csv("data/candidates.csv")
    jobs = pd.read_csv("data/jobs.csv")
    applications = pd.read_csv("data/applications.csv")

    assert candidates["candidate_id"].is_unique
    assert jobs["job_id"].is_unique
    assert applications["application_id"].is_unique
