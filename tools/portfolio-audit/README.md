# Portfolio Audit

A read-only GitHub REST API client to inventory a public repository portfolio, compare genuine stars and forks, and export results to CSV. No dependencies or credentials are required.

## Run

From this directory:

```powershell
py -3.12 repo_audit.py CHARANSAIAMURU --csv audit.csv
py -3.12 -m unittest -v
```

The CSV path must not already exist. The tool respects API errors and does not retry rate-limited requests. It never stars, follows, creates, or changes repositories.

## Verification

Three local tests using simulated API responses cover pagination, username validation and malformed responses. Live API execution has not been tested in the local sandbox.

API reference: https://docs.github.com/en/rest/repos/repos#list-repositories-for-a-user
