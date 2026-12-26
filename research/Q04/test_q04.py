import unittest,json
from q04 import D,check,build

class TestCards(unittest.TestCase):
    def test_all(self):
        build()
        cards=json.loads((D/'cards.json').read_text())
        self.assertEqual(len(cards),11)
        for t in cards:
            x=dict(task=t,status='observable',evidence=[dict(frame=1,observation='synthetic')],measurement='fixture',limitation=None)
            check(x,t,2)
            check(dict(x,status='unassessable',measurement=None,limitation='no clip',evidence=[]),t,0)
            for bad in [dict(task='X'),dict(status='pass'),dict(evidence=[]),dict(evidence=x['evidence']*2),
                        dict(status='uncertain'),dict(extra=True),dict(measurement=' '),
                        *[dict(evidence=[dict(frame=i,observation='fixture')]) for i in [-1,2,True]]]:
                with self.subTest(task=t,bad=bad),self.assertRaises(ValueError):
                    check(dict(x,**bad),t,2)
