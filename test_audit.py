import unittest
import sqlite3
from build import read, assemble, token

class TestAudit(unittest.TestCase):
    def setUp(self):
        self.a,self.b=read('initial'),read('aligned')
    def test_state(self):
        rows,_,_=assemble(self.a,self.b)
        self.assertEqual([(x['blocked_pp'],x['report_pp']) for x in rows if x['grain']=='state'],
                         [(5,4),(-5,1),(1,5),(7,4),(3,3),(4,3),(5,5),(3,6)])
    def test_district(self):
        rows,_,m=assemble(self.a,self.b)
        self.assertEqual((m['districts'],m['matched_printed_district_changes'],m['changed_pp']),(67,67,46))
        self.assertEqual(m['changed_direction'],['CHARLOTTE','TAYLOR','WASHINGTON'])
        self.assertEqual([x['report_pp'] for x in rows if x['area']=='ALACHUA'],[3])
    def test_output_boundary(self):
        _,pub,_=assemble(self.a,self.b)
        self.assertTrue(all('blocked_pp' not in x and 'original23' not in x for x in pub))
    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError): assemble(self.a+self.a[:1],self.b)
    def test_left_only(self):
        with self.assertRaisesRegex(ValueError,'initial unmatched'): assemble(self.a,self.b[1:])
    def test_right_only(self):
        with self.assertRaisesRegex(ValueError,'aligned unmatched'): assemble(self.a[1:],self.b)
    def test_bad_grain(self):
        self.a[0]['grade_band']='3'
        with self.assertRaisesRegex(ValueError,'grain'): assemble(self.a,self.b)
    def test_wrong_change(self):
        self.b[0]['printed_pp']='2'
        with self.assertRaisesRegex(ValueError,'printed column'): assemble(self.a,self.b)
    def test_legend_needed(self):
        self.assertEqual(token('*'),'unmapped')
        self.assertEqual(token('*',{'*'}),'suppressed')
        self.assertEqual(token(''),'blank_unknown')
        self.assertEqual(token('0'),'observed')
    def test_unknown_or_out_of_range(self):
        for v in ['*','','101','-1','12%','NA','S','>95']:
            with self.subTest(v=v),self.assertRaisesRegex(ValueError,'stop and review'):
                self.a[0]['pct23']=v
                assemble(self.a,self.b)
    def test_missing_field(self):
        del self.a[1]['page']
        with self.assertRaisesRegex(ValueError,'schema drift'): assemble(self.a,self.b)
    def test_no_silent_drop(self):
        with self.assertRaisesRegex(ValueError,'coverage'): assemble(self.a[1:],self.b[1:])

if __name__=='__main__': unittest.main()
