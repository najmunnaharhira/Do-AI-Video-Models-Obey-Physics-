import unittest,csv,tempfile,hashlib
from pathlib import Path
from practice import run,stats,DIMS
def save(path,rows):
    with path.open('w',newline='') as f:csv.writer(f).writerows(rows)
def fixture(root):
    links=[['rater','blind_id','supplement','sha256']]
    for r,order in [('R1',[1,2,3]),('R2',[3,1,2])]:
        e=['blind_id task gate verdict reason frame_range landmark measurement error unit uncertainty branding notes'.split()]
        q=['blind_id rater dimension applicability score frame_range evidence'.split()]
        for i,s in enumerate(order,1):
            b=f'{r}-0{i}'
            links.append([r,b,'S0'+str(s),hashlib.sha256(str(s).encode()).hexdigest()])
            e.append([b,'F01','yes' if s<3 else 'no','pass' if s<3 else 'unassessable','fixture','0-1','rim','rise','','','','hidden',''])
            for d in DIMS:
                val='' if d=='conservation' else s
                q.append([b,r,d,'scored' if val else 'inapplicable',val,'0-1','fixture'])
        save(root/(r+'_Events.csv'),e)
        save(root/(r+'_Ratings.csv'),q)
    save(root/'Coordinator.csv',links)
class Test(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.p=Path(t.name);fixture(self.p)
    def test_reordered(self):
        a=run(self.p)
        self.assertEqual(a['gate_matches'],3)
        self.assertEqual(a['both_observable'],2)
        self.assertEqual(a['dimensions']['motion']['linear_kappa'],1)
        self.assertIsNone(a['dimensions']['conservation']['exact'])
    def test_edge(self):
        self.assertIsNone(stats([(4,4)]*3)['linear_kappa'])
        self.assertEqual(stats([(1,5),(5,1)])['linear_kappa'],-1)
    def test_invalid(self):
        for fn,i,j,v in [('Coordinator',1,3,'x'),('Coordinator',1,1,'R1-02'),('R1_Events',1,2,'no'),
             ('R1_Events',1,1,'M01'),('R2_Ratings',1,4,'6'),('R1_Ratings',1,1,'R2'),
             ('R2_Ratings',4,4,'3'),('R1_Ratings',1,6,''),('R1_Ratings',2,2,'persistence')]:
            with self.subTest(fn=fn,i=i,j=j):
                fixture(self.p);p=self.p/(fn+'.csv')
                rows=list(csv.reader(p.read_text().splitlines()));rows[i][j]=v;save(p,rows)
                with self.assertRaises(ValueError):run(self.p)
