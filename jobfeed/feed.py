"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        url = j["url"].split("?")[0]
        k = (j["company"].lower(), j["title"].lower(), normalize_city(j["city"]).lower(), url)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def search(jobs, city=None, role_contains=None, fresher_only=True):
    filtered = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if fresher_only:
        filtered = [j for j in filtered if is_fresher(j)]
    if city:
        target_city = normalize_city(city).lower()
        filtered = [j for j in filtered if normalize_city(j["city"]).lower() == target_city]
    if role_contains:
        pattern = role_contains.lower()
        filtered = [j for j in filtered if pattern in j["title"].lower()]

    # Sort newest first by posted_on
    filtered.sort(key=lambda j: j.get("posted_on", ""), reverse=True)
    return filtered

