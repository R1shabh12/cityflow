import unittest
from main import arrivals,simulate

class TrafficTests(unittest.TestCase):
    def test_conservation(self):
        events=arrivals(100,5,.7,.2)
        for mode in (False,True):
            r=simulate(events,mode); self.assertEqual(r['arrived'],r['served']+r['remaining']); self.assertGreaterEqual(r['mean_wait'],0)
    def test_empty(self): self.assertEqual(simulate([(False,False)]*10)['served'],0)
    def test_repeat(self): self.assertEqual(arrivals(20,7,.5,.5),arrivals(20,7,.5,.5))
