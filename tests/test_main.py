import unittest
from main import analyze_cues

class CueTests(unittest.TestCase):
    def test_valid_pair(self):
        r=analyze_cues([{"cue_id":"LX1","description":"Fade","standby_order":"1","go_order":"2"}])
        self.assertEqual(r["errors"],[])
    def test_go_without_standby(self):
        r=analyze_cues([{"cue_id":"S1","description":"Sound","standby_order":"","go_order":"1"}])
        self.assertTrue(any("without standby" in x for x in r["errors"]))
    def test_duplicate_ids(self):
        row={"cue_id":"LX1","description":"A"}
        self.assertTrue(any("duplicate cue_id" in x for x in analyze_cues([row,row])["errors"]))
if __name__=="__main__": unittest.main()
