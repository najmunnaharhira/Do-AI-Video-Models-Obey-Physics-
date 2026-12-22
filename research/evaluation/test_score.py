import tempfile, unittest
from score import *

class Pilot(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.p=Path(root.name)/"round"
        key=self.p.parent/"key.csv"
        write(key,KEY,[dict(attempt_id="P"+t,blind_clip_id=f"K{k}",task=t)
                       for k,t in enumerate(TASKS)])
        prepare(key,self.p)
        for who in "AB":
            for kind,fields in [("events",E),("ratings",R)]:
                path=self.p/f"{who}_{kind}.csv"
                rows=list(read(path,fields))
                for r in rows:
                    if kind=="events":
                        task=r["task"]
                        r.update(interval="0-1s",evidence="fixture",branding="hidden",gate="yes",
                            verdict="pass",reason="")
                        if task in UNITS:
                            r.update(verdict="pending",error="0.03",unit=UNITS[task])
                        if task=="F02":
                            r.update(gate="no",verdict="unassessable",reason="CUT")
                        if task=="M04" and who=="B":
                            r.update(verdict="fail")
                    else:
                        r.update(score="5",applicability="scored",timestamp_or_frame="0",notes="fixture")
                        if r["dimension"]=="conservation":
                            r.update(score="",applicability="inapplicable")
                path.unlink()
                write(path,fields,rows)

    def test_round(self):
        r=review(self.p)
        self.assertEqual((r["clips"],len(r["numeric_pairs"]),len(r["review"])),(11,5,1))
        self.assertEqual(r["dimensions"]["conservation"]["excluded"],11)
        self.assertIsNone(r["dimensions"]["motion"]["linear_kappa"])

    def test_kappa(self):
        self.assertEqual(agreement([(1,1),(5,5)])["linear_kappa"],1)
        self.assertEqual(agreement([(1,5),(5,1)])["linear_kappa"],-1)
        self.assertAlmostEqual(agreement([(1,1),(2,3),(3,3)])["linear_kappa"],2/3)
        self.assertIsNone(agreement([])["exact"])

    def test_bad_forms(self):
        for name,fields in [("events",E),("ratings",R)]:
            path=self.p/f"A_{name}.csv"
            rows=list(read(path,fields))
            for broken in [rows[:-1],rows+rows[:1]]:
                path.unlink()
                write(path,fields,broken)
                with self.assertRaises(ValueError): review(self.p)
            path.unlink()
            write(path,fields,rows)
        path=self.p/"B_events.csv"
        rows=list(read(path,E))
        row=next(r for r in rows if r["task"]=="M01")
        for change in [dict(unit="deg"),dict(unit="ratio",error="nan"),dict(error="0",verdict="pass")]:
            row.update(change)
            path.unlink()
            write(path,E,rows)
            with self.assertRaises(ValueError): review(self.p)
