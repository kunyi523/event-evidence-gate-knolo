import unittest
from event_gate import EvidenceGate

class TestEvidenceGate(unittest.TestCase):
    def setUp(self): self.g = EvidenceGate(max_age=2_000, future_slack=100)
    def test_repeat_does_not_extend(self):
        self.assertTrue(self.g.receive(('feed','instrument','A'), 1_000, 1_100, 10_000))
        self.assertFalse(self.g.receive(('feed','instrument','A'), 1_000, 1_200, 10_100))
        self.assertTrue(self.g.check(('feed','instrument','A'),11_899))
        self.assertFalse(self.g.check(('feed','instrument','A'),11_900))
    def test_future_rejected(self):
        self.assertFalse(self.g.receive(('feed','instrument','A'),1_201,1_100,10_000))
        self.assertTrue(self.g.receive(('feed','instrument','B'),1_050,1_100,10_000))
    def test_small_clock_skew_does_not_extend(self):
        key=('feed','instrument','A')
        self.assertTrue(self.g.receive(key,1_150,1_100,10_000))
        self.assertTrue(self.g.check(key,11_999))
        self.assertFalse(self.g.check(key,12_000))
    def test_exact_identity_and_receive_time(self):
        key=('feed','instrument','A')
        self.assertTrue(self.g.receive(key,1_000,1_100,10_000))
        self.assertFalse(self.g.check(('feed','instrument','B'),10_100))
        self.assertFalse(self.g.check(key,9_999))
    def test_missing_identity_rejected(self):
        self.assertFalse(self.g.receive(('feed','instrument',''),1000,1100,10000))
        self.assertFalse(self.g.check(('feed','instrument',''),10001))
    def test_rejected_old_event(self):
        self.assertFalse(self.g.receive(('feed','instrument','A'),100,2_100,10_000))

if __name__=='__main__': unittest.main()
