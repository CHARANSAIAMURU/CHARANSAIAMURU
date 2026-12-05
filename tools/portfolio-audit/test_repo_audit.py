import io
import json
import unittest
from repo_audit import fetch_repos


def item(i):
    return {'name': f'project-{i}', 'stargazers_count': i, 'forks_count': 0,
            'language': 'Python', 'archived': False, 'html_url': f'https://github.com/example/project-{i}'}


class AuditTests(unittest.TestCase):
    def test_pagination_and_mapping(self):
        calls = []
        def opener(req, timeout):
            calls.append(req.full_url)
            rows = [item(i) for i in range(100)] if len(calls) == 1 else [item(100)]
            return io.BytesIO(json.dumps(rows).encode())
        rows = list(fetch_repos('example', opener))
        self.assertEqual(len(rows), 101)
        self.assertTrue(calls[1].endswith('page=2'))
        self.assertEqual(rows[-1]['stars'], 100)

    def test_invalid_owner_rejected(self):
        with self.assertRaises(ValueError):
            list(fetch_repos('../bad'))

    def test_unexpected_response_rejected(self):
        with self.assertRaises(ValueError):
            list(fetch_repos('example', lambda *a, **kw: io.BytesIO(b'{}')))


if __name__ == '__main__':
    unittest.main()
