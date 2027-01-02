import unittest

from ..credentials import seeded_auth_token


class TestSeededAuthToken(unittest.TestCase):
    def test_seeded_auth(self):
        self.assertEqual(
            seeded_auth_token('foo', 'bar', 'baz'),
            'a1772771619252d7f77e7a626115d0653934f61a6cc0fb7ac03ccc81b852f7c6'
        )
