"""Simple ETL that fetches a careers page, extracts job blocks, and normalizes titles."""
import requests
from bs4 import BeautifulSoup
import re

ROLE_MAP = {
    r"senior|sr\\b": "senior",
    r"lead\\b": "lead",
    r"principal\\b": "principal",
    r"junior|jr\\b": "junior",
    r"backend|back-end|server": "backend_engineer",
    r"frontend|front-end|react|angular|vue": "frontend_engineer",
    r"full[ -]?stack": "fullstack_engineer",
}

SKILL_KEYWORDS = ["python", "java", "golang", "react", "aws", "docker", "kubernetes"]


def fetch_jobs_from_careers(url):
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    items = []
    for a in soup.find_all('a', href=True):
        text = a.get_text(separator=' ', strip=True)
        href = a['href']
        if len(text) > 5 and re.search(r"job|engineer|developer|manager", text, re.I):
            items.append({'title': text, 'url': href})
    return items


def normalize_title(title):
    t = title.lower()
    role = 'unknown'
    seniority = 'mid'
    for pat, can in ROLE_MAP.items():
        if re.search(pat, t):
            if can in ['senior','lead','principal','junior']:
                seniority = can
            else:
                role = can
    if role == 'unknown':
        if 'backend' in t or 'server' in t:
            role = 'backend_engineer'
        elif 'front' in t or 'react' in t:
            role = 'frontend_engineer'
    return {'role': role, 'seniority': seniority}


def extract_skills(text):
    found = []
    t = text.lower()
    for k in SKILL_KEYWORDS:
        if k in t:
            found.append(k)
    return found


if __name__ == '__main__':
    url = 'https://example.com/careers'
    jobs = fetch_jobs_from_careers(url)
    for j in jobs:
        norm = normalize_title(j['title'])
        print(j['title'], '->', norm)
