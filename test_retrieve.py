import unittest
from retrieve import context
class RetrievalTests(unittest.TestCase):
    def test_patch(self): self.assertEqual(context('patch compliance')['sources'][0]['id'],'RB-02')
    def test_unknown(self): self.assertEqual(context('astronomy')['status'],'insufficient_evidence')
    def test_citations(self): self.assertTrue(all('id' in d for d in context('malware alert')['sources']))
if __name__ == '__main__': unittest.main()
