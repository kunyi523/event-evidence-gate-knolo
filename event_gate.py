"""Small deterministic evidence-age model for synthetic event records (ms)."""
class EvidenceGate:
    def __init__(self, max_age, future_slack):
        if max_age <= 0 or future_slack < 0:
            raise ValueError('invalid policy')
        self.max_age, self.future_slack = max_age, future_slack
        self._records = {}

    def receive(self, key, event_wall, received_wall, received_mono):
        if not isinstance(key, tuple) or len(key) != 3 or not all(isinstance(k, str) and k for k in key):
            return False
        if key in self._records:
            return False
        delay = received_wall - event_wall
        if delay < -self.future_slack or delay >= self.max_age:
            return False
        expiry = received_mono + self.max_age - max(0, delay)
        self._records[key] = (received_mono, expiry)
        return True

    def check(self, key, decision_mono):
        bounds = self._records.get(key)
        return bounds is not None and bounds[0] <= decision_mono < bounds[1]
