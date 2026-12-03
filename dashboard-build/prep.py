import pandas as pd, json, sys
d=sys.argv[1]
a=pd.read_excel(d+'AU_Mobility_Report_with_COVID_Cases.xlsx',sheet_name='AU_Mobility_Report_with_COVID_C')
cats=['retail_and_recreation','grocery_and_pharmacy','parks','transit_stations','workplaces','residential']
a['m']=a.date.dt.strftime('%Y-%m')
g=a.groupby(['sub_region_1','m'])
mob=g[[c+'_percent_change_from_baseline' for c in cats]].mean().round(1)
cases=g.covid_cases.sum()
months=sorted(a.m.unique())
states={}
for s in sorted(a.sub_region_1.unique()):
    st={'cases':[int(cases[(s,m)]) for m in months]}
    for c in cats: st[c]=[None if pd.isna(v) else float(v) for v in mob.loc[s][c+'_percent_change_from_baseline'].reindex(months)]
    states[s]=st
f=pd.read_excel(d+'Filtered_AU_Mobility_Report.xlsx')
f['m']=f.date.dt.strftime('%Y-%m')
cg=f.groupby(['sub_region_1','sub_region_2','m'])[[c+'_percent_change_from_baseline' for c in cats]].mean().round(1)
councils={}
for (s,cn),grp in cg.groupby(level=[0,1]):
    grp=grp.droplevel([0,1]).reindex(months)
    councils.setdefault(s,{})[cn]={c:[None if pd.isna(v) else float(v) for v in grp[c+'_percent_change_from_baseline']] for c in cats}
r=pd.read_excel(d+'Residence returning home international.xlsx'); r=r.rename(columns={r.columns[0]:'d'})
v=pd.read_excel(d+'Vistors short term.xlsx'); v=v.rename(columns={v.columns[0]:'d'})
travel={'months':v.d.dt.strftime('%Y-%m').tolist(),'visitors':v.Travel.tolist(),'visitor_cases':v.Cases.tolist(),
 'res_months':r.d.dt.strftime('%Y-%m').tolist(),
 'residents':{'New South Wales':r['New South Wales'].tolist(),'Victoria':r['Victoria'].tolist(),'Queensland':r['Queensland'].tolist()},
 'res_cases':{'New South Wales':r['NSW_cases'].tolist(),'Victoria':r['Vic_cases'].tolist(),'Queensland':r['Qls_cases'].tolist()}}
json.dump({'months':months,'cats':cats,'states':states,'councils':councils,'travel':travel},open(sys.argv[2],'w'),separators=(',',':'))
