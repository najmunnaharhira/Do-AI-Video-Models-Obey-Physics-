import random
from sklearn.metrics import cohen_kappa_score
from practice import stats
r=random.Random(17)
for _ in range(500):
    x=[r.randint(1,5) for i in range(12)]
    y=[r.randint(1,5) for i in range(12)]
    reference=cohen_kappa_score(x,y,labels=[1,2,3,4,5],weights='linear')
    if abs(stats(list(zip(x,y)))['linear_kappa']-reference)>=1e-10:
        raise ValueError('Kappa mismatch')
print('500 synthetic comparisons matched')
