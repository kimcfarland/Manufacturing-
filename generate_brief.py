#!/usr/bin/env python3
"""Simple script to fetch Crossref metadata for a short list of DOIs and print formatted citations.

This is a convenience helper — the site is already static. Run with Python 3 and `requests` installed.
"""
import requests
import json

DOIS = [
    "10.1021/acs.cgd.3c01274",
    "10.2514/1.A36325",
    "10.1007/978-3-030-30881-0_5",
    "10.1201/b18893-14",
    "10.2514/6.1975-2002",
]

def fetch(doi):
    url = f"https://api.crossref.org/works/{doi}"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    return r.json().get("message", {})

def fmt_citation(m):
    authors = m.get("author", [])
    if authors:
        first = authors[0]
        name = f"{first.get('family','')}, {first.get('given','') or ''}".strip(', ')
    else:
        name = ""
    title = m.get('title', [''])[0]
    year = (m.get('issued') or {}).get('date-parts', [[None]])[0][0]
    doi = m.get('DOI')
    container = (m.get('container-title') or [None])[0]
    return f"{name} ({year}). {title}. {container or ''} DOI: https://doi.org/{doi}"

def main():
    out = []
    for d in DOIS:
        try:
            m = fetch(d)
            out.append(m)
            print(fmt_citation(m))
        except Exception as e:
            print(f"Failed to fetch {d}: {e}")

    with open('crossref_metadata.json', 'w') as f:
        json.dump(out, f, indent=2)

if __name__ == '__main__':
    main()
