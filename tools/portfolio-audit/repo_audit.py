"""Read-only GitHub REST client for inspecting a public repository portfolio.

Usage: python repo_audit.py CHARANSAIAMURU --csv audit.csv
No account token is required for public repositories.
"""
import argparse
import csv
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def fetch_repos(owner, opener=urlopen):
    if not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})', owner):
        raise ValueError('Invalid GitHub username')
    page = 1
    while True:
        url = f'https://api.github.com/users/{owner}/repos?per_page=100&type=owner&page={page}'
        req = Request(url, headers={'Accept': 'application/vnd.github+json',
                                    'User-Agent': 'portfolio-repo-audit',
                                    'X-GitHub-Api-Version': '2022-11-28'})
        with opener(req, timeout=15) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError('Unexpected GitHub API response')
        for repo in batch:
            yield {'name': repo['name'], 'stars': repo['stargazers_count'],
                   'forks': repo['forks_count'], 'language': repo.get('language') or '',
                   'archived': repo['archived'], 'url': repo['html_url']}
        if len(batch) < 100:
            return
        page += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('owner')
    parser.add_argument('--csv', metavar='PATH', help='Write the report to a CSV file')
    args = parser.parse_args()
    try:
        rows = sorted(fetch_repos(args.owner), key=lambda r: (-r['stars'], r['name'].lower()))
        if args.csv:
            with open(args.csv, 'x', encoding='utf-8', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=['name', 'stars', 'forks', 'language', 'archived', 'url'])
                writer.writeheader()
                writer.writerows(rows)
        print(json.dumps(rows, indent=2))
    except HTTPError as exc:
        print(f'GitHub API returned HTTP {exc.code}. Rate limit or access restrictions may apply.', file=sys.stderr)
        return 1
    except (URLError, OSError, ValueError, KeyError) as exc:
        print(f'Audit failed: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
