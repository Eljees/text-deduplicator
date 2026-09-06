import unittest
from text_deduplicator.__main__ import find, similarity
class Tests(unittest.TestCase):
 def test_similarity_and_groups(self):
  self.assertEqual(similarity("a b c","a b c"),1); rows=find("Alpha beta gamma.\n\nAlpha beta gamma.\n\nCompletely different.",.8); self.assertTrue(rows[0]["exact"])
if __name__=="__main__": unittest.main()
