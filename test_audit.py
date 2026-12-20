import unittest,json
from pathlib import Path
from audit import assess
class Tests(unittest.TestCase):
    def setUp(self): self.b=json.loads(Path("baseline.json").read_text())
    def test_compliant(self): self.assertTrue(all(x["status"]=="PASS" for x in assess(self.b,self.b)))
    def test_missing(self): self.assertTrue(all(x["status"]=="FAIL" for x in assess({},self.b)))
    def test_integer_types(self): self.assertEqual(assess({"policy":True},{"policy":1})[0]["status"],"FAIL")
    def test_wrong_value(self): self.assertEqual(assess({"policy":0},{"policy":1})[0]["status"],"FAIL")
if __name__=="__main__":unittest.main()
