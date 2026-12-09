"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}

DATE_KEYS = ("posted_on", "posted_at", "posted_date", "date", "created_at", "posted")

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def _sort_key(job):
    for key in DATE_KEYS:
        if key in job and job[key] is not None:
            return str(job[key])
    return ""


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role keyword, and fresher eligibility; return newest first."""
    target_city = normalize_city(city).lower() if city and city.strip() else None
    keyword = role_contains.strip().lower() if role_contains and role_contains.strip() else None

    results = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue

        norm_city = normalize_city(j["city"])
        if target_city and norm_city.lower() != target_city:
            continue

        title = str(j.get("title", ""))
        if keyword and keyword not in title.lower():
            continue

        results.append(dict(j, city=norm_city))

    results.sort(key=_sort_key, reverse=True)
    return results