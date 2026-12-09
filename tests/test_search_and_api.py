import copy
from app import app
from jobfeed.feed import search

SAMPLE_JOBS = [
    {"company": "Acme", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_at": "2026-01-10"},
    {"company": "Beta", "title": "Senior Analyst", "city": "Pune", "experience": "3-5 yrs", "posted_at": "2026-01-12"},
    {"company": "Gamma", "title": "Backend Intern", "city": "bangalore", "experience": "Internship", "posted_at": "2026-01-15"},
    {"company": "Delta", "title": "Business Analyst", "city": "pune", "experience": "Fresher", "posted_at": "2026-01-20"},
]


def test_search_filters_and_immutability():
    original = copy.deepcopy(SAMPLE_JOBS)

    all_fresher = search(SAMPLE_JOBS)
    assert len(all_fresher) == 3
    assert all_fresher[0]["company"] == "Delta"

    assert len(search(SAMPLE_JOBS, city="Bengaluru")) == 1
    assert len(search(SAMPLE_JOBS, role_contains="ANALYST")) == 2
    assert len(search(SAMPLE_JOBS, city="Pune", role_contains="analyst")) == 2
    assert len(search(SAMPLE_JOBS, city="Pune", role_contains="analyst", fresher_only=False)) == 3
    assert search(SAMPLE_JOBS, city="Jaipur") == []
    assert len(search(SAMPLE_JOBS, city="   ", role_contains="")) == 3
    assert SAMPLE_JOBS == original


def test_get_jobs_endpoint():
    client = app.test_client()

    res = client.get("/jobs?city=Pune&q=analyst")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)

    res_empty = client.get("/jobs?city=NonExistentCity")
    assert res_empty.status_code == 200
    assert res_empty.get_json() == []

    res_bad = client.get("/jobs?fresher_only=maybe")
    assert res_bad.status_code == 400
