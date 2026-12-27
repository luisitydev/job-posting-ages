"""See how long a company's jobs have been open.

    python check_company.py ramp
    python check_company.py https://jobs.lever.co/palantir

Looks the company up in companies.csv and reads its public job feed.
Works for Greenhouse, Ashby, Lever, Recruitee and Breezy HR. Python 3.9+, nothing to install.
"""
import csv
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DATE_FIELD = {
    'Greenhouse': 'first_published', 'Ashby': 'publishedAt', 'Lever': 'createdAt',
    'Recruitee': 'published_at', 'Breezy HR': 'published_date',
}


def find(text):
    text = text.strip().rstrip('/').lower()
    with open(Path(__file__).with_name('companies.csv'), encoding='utf-8', newline='') as file:
        rows = [r for r in csv.DictReader(file) if r['hiring_system'] in DATE_FIELD]
    exact = [r for r in rows if text in (r['board_id'].lower(), r['company'].lower(), r['careers_page'].lower())]
    return exact or [r for r in rows if text in r['company'].lower() or text in r['board_id'].lower()]


def days_open(value):
    if isinstance(value, (int, float)):
        date = datetime.fromtimestamp(value / 1000, timezone.utc)
    else:
        value = value.replace(' UTC', '+00:00').replace('Z', '+00:00')
        date = datetime.fromisoformat(value)
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - date).days


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    matches = find(' '.join(sys.argv[1:]))
    if not matches:
        sys.exit('Not in the list, or its hiring system is not supported by this script.')
    if len(matches) > 1:
        print('Several matches, using the first:', ', '.join(f"{r['board_id']} ({r['hiring_system']})" for r in matches[:6]))
    row = matches[0]
    request = urllib.request.Request(row['job_feed'], headers={'User-Agent': 'job-ages/1.0'})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    jobs = data if isinstance(data, list) else data.get('jobs') or data.get('offers') or []
    field = DATE_FIELD[row['hiring_system']]
    result = sorted(((days_open(j[field]), j.get('title') or j.get('text') or j.get('name')) for j in jobs if j.get(field)), reverse=True)
    if not result:
        sys.exit('This company has no open jobs with a date.')
    old = sum(days > 365 for days, _ in result)
    print(f"{row['company'] or row['board_id']}: {len(result)} open jobs, {old} posted more than a year ago\n")
    for days, title in result[:15]:
        print(f'{days:>6} days  {title}')


if __name__ == '__main__':
    main()
