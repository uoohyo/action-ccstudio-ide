import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('sync', ROOT / '.github/scripts/sync_versions.py')
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class BadgeTests(unittest.TestCase):
    def test_only_confirmed_tags_and_releases_are_advertised(self):
        rows = [dict(item='v1.9.0', operation='tag', status='unchanged'),
                dict(item='v1.9.0', operation='release', status='unchanged'),
                dict(item='v1.10.0', operation='tag', status='created'),
                dict(item='v1.10.0', operation='release', status='failed'),
                dict(item='v1.11.0', operation='tag', status='skipped')]
        self.assertEqual(sync.reconciled_versions(rows), ['1.9.0'])
        self.assertEqual(sync.reconciled_versions([]), [])
