"""Design sensitivity only, not an empirical power estimate."""
import csv,math
def scenarios():
    # Each arm has n replicates per task. Each domain carries 1/3 weight.
    ss=sum(1/(9*t) for t in (5,3,3))
    for n in (3,5,10,20,40):
        for rho in (0,.1,.3):
            se=math.sqrt(.5*ss*(1+(n-1)*rho)/n)
            yield [n,22*n,88*n,rho,round(se,5),round(1.96*se,5),round((1-.1**n)**22,6)]
if __name__=='__main__':
    import sys
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('repeats slots_per_version slots_four_versions within_cell_correlation se normal_halfwidth all_cells_issued_probability_at_90pct_independent_issuance'.split())
    w.writerows(scenarios())
