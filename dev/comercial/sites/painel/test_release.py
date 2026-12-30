"""Somente estado de teste local. Não acessa a VPS."""
from unittest import TestCase
import release


class Release(TestCase):
    def test_integrity(self):
        self.assertEqual(7,len(release.FILES))
        for name,expected in release.FILES.items():
            self.assertEqual(expected,release.digest((release.HERE/name).read_bytes()))

    def test_rollback(self):
        history = [b'antes']
        def health():
            if history[-1] == b'depois':
                raise RuntimeError('falha na saúde')
        with self.assertRaisesRegex(RuntimeError,'saúde'):
            release.transition(b'antes',b'depois',True,lambda:history[-1],history.append,
                               lambda:None,health,self.assertFalse)
        self.assertEqual(history,[b'antes',b'depois',b'antes'])

    def test_conflict(self):
        writes=[]
        with self.assertRaisesRegex(RuntimeError,'mudou'):
            release.transition(b'antes',b'depois',True,lambda:b'concorrente',writes.append,
                               lambda:None,lambda:None,self.assertTrue)
        self.assertFalse(writes)

    def test_apply_and_back(self):
        history=[b'antes']
        for old,new,mode in [(b'antes',b'depois',True),(b'depois',b'antes',False)]:
            release.transition(old,new,mode,lambda:history[-1],history.append,lambda:None,lambda:None,
                               lambda latest:self.assertEqual(latest,mode))
            self.assertEqual(history[-1],new)

    def test_anonymous(self):
        from unittest.mock import patch
        page=b'data-seo-checks="v2" id="se-review"'
        with patch('release.read_route',return_value=page),patch('release.subprocess.check_output',return_value=b'200'):
            with self.assertRaises(RuntimeError):release.check_http(True)
