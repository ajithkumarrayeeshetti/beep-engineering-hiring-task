from jobfeed.feed import load, search

def test_search_default_fresher_only():
    jobs = load()
    results = search(jobs)
    assert all(r['experience'].lower().find('fresher') != -1 or r['experience'].lower().find('intern') != -1 or '0' in r['experience'] or '1' in r['experience'] for r in results)

def test_search_city_filtering():
    jobs = load()
    results = search(jobs, city="Pune", fresher_only=False)
    assert all(r['city'] == 'Pune' for r in results)

def test_search_role_filtering():
    jobs = load()
    results = search(jobs, role_contains="Analyst", fresher_only=False)
    assert all("analyst" in r['title'].lower() for r in results)

def test_search_combined_filters():
    jobs = load()
    results = search(jobs, city="Pune", role_contains="Analyst", fresher_only=False)
    assert all(r['city'] == 'Pune' and "analyst" in r['title'].lower() for r in results)

def test_case_insensitive_matching():
    jobs = load()
    results = search(jobs, city="pune", role_contains="ANALYST", fresher_only=False)
    assert len(results) > 0
    assert all(r['city'] == 'Pune' and "analyst" in r['title'].lower() for r in results)

def test_empty_input():
    assert search([], city="Pune") == []

def test_no_results():
    jobs = load()
    assert search(jobs, city="NonExistentCity") == []

def test_disabled_fresher_filtering():
    jobs = load()
    results = search(jobs, fresher_only=False)
    assert len(results) > len(search(jobs, fresher_only=True))

def test_input_immutability():
    jobs = load()
    original_len = len(jobs)
    search(jobs, city="Pune")
    assert len(jobs) == original_len
