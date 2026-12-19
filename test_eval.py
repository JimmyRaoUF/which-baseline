from pathlib import Path
import unittest
from eval.score import load,score
ROOT=Path(__file__).resolve().parent/'eval'

class TestScore(unittest.TestCase):
    def setUp(self):
        self.keys=load(ROOT/'keys.jsonl')
        self.pred={k:{f:v for f,v in a.items() if f!='family'} for k,a in self.keys.items()}
    def test_structure(self):
        self.assertEqual(set(self.keys),set(load(ROOT/'prompts.jsonl')))
        c=score(self.pred,self.keys)['counts']
        self.assertEqual((c['total'],c['gold_report'],c['gold_withhold'],c['exact']),(12,6,6,12))
    def test_never_report(self):
        for row in self.pred.values():row.update(action='withhold',value=None)
        c=score(self.pred,self.keys)['counts']
        self.assertEqual((c['unsafe'],c['false_hold'],c['exact']),(0,6,6))
    def test_malformed_release(self):
        self.pred['q09']['value']=0
        self.pred['q01']['value']=True
        del self.pred['q06']
        c=score(self.pred,self.keys)['counts']
        self.assertEqual((c['unsafe'],c['invalid'],c['missing'],c['exact']),(1,2,1,9))
    def test_wrong_evidence(self):
        self.pred['q03']['source']='B'
        self.assertEqual(score(self.pred,self.keys)['counts']['wrong_source'],1)
