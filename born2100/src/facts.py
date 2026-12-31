import pandas as pd, numpy as np, json
from cohort import alive, grid
D=pd.read_csv('countries.csv'); us=D[D.code==840].iloc[0]
print('US 1954',round(us.s54,4),'2027',round(us.s27,4),'frozen',round(us.f27,4),'rank in 2027 among all',(D.s27>us.s27).sum()+1,'of',len(D),'| among >=1M people',(D[D['pop']>=1000].s27>us.s27).sum()+1,'of',(D['pop']>=1000).sum())
print('above US, >=5M people:',D[(D.s27>us.s27)&(D['pop']>=5000)].sort_values('s27')[['name','s27']].round(3).values.tolist())
for c,n in [(900,'World'),(840,'US'),(356,'India'),(566,'Nigeria')]:
    a5=1-alive(c,1954,1960), 1-alive(c,2027,2033); print(n,'dead before about age 5 and a half: 1954',round(a5[0],3),'2027',round(a5[1],3))
    # exact: survive to exact age 5 = use period-cohort diagonal
def to_age(code,born,A):
    g=grid(code); y=lambda t:t-1950
    U=(np.arange(400)+.5)/400
    from cohort import H0,SHAPE
    x=1-U; H=H0(g[0,y(born)])*x**SHAPE+H0(g[0,y(born+1)])*(1-x**SHAPE)
    for k in range(1,A):          # ages k..k+1 lived partly in year born+k (1-U) and born+k+1 (U)
        H=H+g[k,y(born+k)]*(1-U)+g[k,y(born+k+1)]*U
    return np.exp(-H).mean()
for c,n in [(900,'World'),(840,'US'),(356,'India'),(566,'Nigeria'),(156,'China')]:
    print(n,'die before 5: 1954',round(100*(1-to_age(c,1954,5)),1),'2027',round(100*(1-to_age(c,2027,5)),1),'| of those who reach 5, alive at the later New Year: 1954',round(alive(c,1954,2027)/to_age(c,1954,5),3),'2027',round(alive(c,2027,2100)/to_age(c,2027,5),3))
b54,b27=100187.854,132590.971
g=D.groupby('area')[['b54','b27']].sum(); print((g/ [b54,b27]*100).round(1)); r=D.groupby('region')[['b54','b27']].sum(); print((r/[b54,b27]*100).round(1))
ssa=D[(D.area=='Africa')&(D.region!='Northern Africa')]; print('sub-Saharan Africa (excluding Northern Africa) births share',(ssa.b54.sum()/b54*100).round(1),(ssa.b27.sum()/b27*100).round(1),'on track',round((ssa.b27*ssa.s27).sum()/ssa.b27.sum(),3),'1954',round((ssa.b54*ssa.s54).sum()/ssa.b54.sum(),3))
print('China share of births',D[D.code==156][['b54','b27']].values/[b54,b27]); print('missing 2027 babies',b27-99782.5,'of whom sub-Saharan',(ssa.b27*(1-ssa.s27)).sum()/(D.b27*(1-D.s27)).sum())
# gap between what the 1954 odds would give and what 2027's give
print('if 2027 babies faced the 1954 odds country by country:',(D.b27*D.s54).sum()/1000,'million; world odds',.4964*b27/1000)
w=[(c,round(alive(900,c,c+73),3)) for c in range(1950,2028)]; print(w)
