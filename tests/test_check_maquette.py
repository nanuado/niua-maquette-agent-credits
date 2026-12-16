import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent/"scripts"))
from check_maquette import check
GOOD='<html><head><title>X</title><meta name="viewport" content="width=device-width"></head><body><img src="a.jpg" alt="A"><img src="b.jpg" alt="B"></body></html>'
class T(unittest.TestCase):
    def test_good(self): self.assertEqual(check(GOOD),[])
    def test_blur(self): self.assertTrue(any("blur" in e for e in check(GOOD+"<style>.x{backdrop-filter:blur(9px)}</style>")))
    def test_dup_alt(self):
        bad=GOOD.replace('src="b.jpg" alt="B"','src="a.jpg"')
        self.assertTrue(any("doublon" in e for e in check(bad)))
        self.assertTrue(any("alt" in e for e in check(bad)))
if __name__=="__main__": unittest.main()
