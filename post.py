import pandas as pd, numpy as np, warnings
warnings.filterwarnings('ignore')
from sklearn.metrics import roc_auc_score
P=pd.read_pickle('preds.pkl'); rng=np.random.default_rng(7)
rows=[];fair=[]
for h,te in P.items():
    y=te[f'y{h}'].values; cl=te.client_id.values
    codes,uni=pd.factorize(cl); order=np.argsort(codes,kind='stable'); starts=np.searchsorted(codes[order],np.arange(len(uni)+1))
    mods=['p_persistence','p_LR','p_GB']; X={m:te[m].values for m in mods}
    est={m:roc_auc_score(y,X[m]) for m in mods}
    dr={m:[] for m in mods}; dd={m:[] for m in ['p_LR','p_GB']}
    for b in range(100):
        pick=rng.integers(0,len(uni),len(uni))
        idx=np.concatenate([order[starts[i]:starts[i+1]] for i in pick])
        yb=y[idx]
        if yb.min()==yb.max(): continue
        a={m:roc_auc_score(yb,X[m][idx]) for m in mods}
        for m in mods: dr[m].append(a[m])
        for m in dd: dd[m].append(a[m]-a['p_persistence'])
    for m in mods:
        lo,hi=np.percentile(dr[m],[2.5,97.5])
        r={'h':h,'model':m,'auc':est[m],'lo':lo,'hi':hi,'n':len(te),'rate':y.mean()}
        if m in dd: 
            r['d']=est[m]-est['p_persistence']; r['dlo'],r['dhi']=np.percentile(dd[m],[2.5,97.5])
        rows.append(r)
    # fairness audit for LR (audit only)
    te=te.copy(); te['age_n']=pd.to_numeric(te.age,errors='coerce')
    te['ageg']=pd.cut(te.age_n,[0,24,44,64,120],labels=['<25','25-44','45-64','65+']).astype(str)
    te['gen']=te.gender.astype(str).where(te.gender.astype(str).isin(['Female','Male']),'Other/unknown')
    te['vet']=np.where(te.veteran.astype(str).str.startswith('Yes, I am')|te.veteran.astype(str).str.contains("I'm a Veteran"),'Veteran','Not veteran/unknown')
    for col in ['gen','vet','ageg']:
        for g,s in te.groupby(col):
            yy=s[f'y{h}']
            if yy.sum()>=30 and yy.nunique()>1:
                fair.append({'h':h,'attr':col,'group':g,'n':len(s),'obs':yy.mean(),'pred':s.p_LR.mean(),'auc':roc_auc_score(yy,s.p_LR),'flag_top10':(s.p_LR>=te.p_LR.quantile(0.9)).mean()})
R=pd.DataFrame(rows); R.to_csv('results_ind_ci.csv',index=False); F=pd.DataFrame(fair); F.to_csv('fairness_ind.csv',index=False)
pd.set_option('display.width',200)
print(R.round(3).to_string()); print(F[F.h.isin([90,365])].round(3).to_string())
