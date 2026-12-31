"""Percent of each birth year alive on Jan. 1, 2027, 1950 to 2026, plus the percent of 2027's babies on track to see 2100, one character per number."""
import pandas as pd, json, re
from cohort import alive
NAMES={'United States of America':'United States','Viet Nam':'Vietnam','Republic of Korea':'South Korea',"Dem. People's Republic of Korea":'North Korea','Iran (Islamic Republic of)':'Iran','Russian Federation':'Russia','Turkiye':'Turkey','Türkiye':'Turkey','Bolivia (Plurinational State of)':'Bolivia','Venezuela (Bolivarian Republic of)':'Venezuela',"Lao People's Democratic Republic":'Laos','Syrian Arab Republic':'Syria','Republic of Moldova':'Moldova','United Republic of Tanzania':'Tanzania','Brunei Darussalam':'Brunei',"Cote d'Ivoire":'Ivory Coast',"Côte d'Ivoire":'Ivory Coast','State of Palestine':'Palestinian territories','China, Hong Kong SAR':'Hong Kong','China, Macao SAR':'Macao','China, Taiwan Province of China':'Taiwan','Kosovo (under UNSC res. 1244)':'Kosovo','Micronesia (Fed. States of)':'Micronesia','Falkland Islands (Malvinas)':'Falkland Islands','Democratic Republic of the Congo':'Democratic Republic of Congo','Congo':'Republic of Congo','Cabo Verde':'Cape Verde','Reunion':'Réunion','Curacao':'Curaçao','Wallis and Futuna Islands':'Wallis and Futuna','Saint Martin (French part)':'Saint Martin','Sint Maarten (Dutch part)':'Sint Maarten','Bonaire, Sint Eustatius and Saba':'Bonaire'}
THE={'United States','United Kingdom','Netherlands','Philippines','Bahamas','Gambia','Maldives','Comoros','Solomon Islands','Marshall Islands','Czech Republic','Central African Republic','Dominican Republic','Democratic Republic of Congo','Republic of Congo','United Arab Emirates','Palestinian territories','Cayman Islands','Cook Islands','Faroe Islands','Falkland Islands','Northern Mariana Islands','Turks and Caicos Islands','British Virgin Islands','United States Virgin Islands','Isle of Man','Seychelles'}
A='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%()*+,-./:;=?@[]^_{|}~àâäåæçèéêëîïðñò'; assert len(A)>=101 and len(set(A))==len(A),len(A)
D=pd.read_csv('countries.csv'); pa=pd.concat([pd.read_pickle('popProjAge.pkl')[['country_code','year','age','pop']]]); mi=pd.concat([pd.read_pickle('misc1dt.pkl')[['country_code','year','births']],pd.read_pickle('miscproj1dt.pkl')[['country_code','year','births']]])
rows=[]
wb=mi[mi.country_code==900].set_index('year').births; w26=pa[(pa.country_code==900)&(pa.year==2026)].set_index('age')['pop']; w99=pa[(pa.country_code==900)&(pa.year==2099)].set_index('age')['pop']
rows.append(['the world','World']+[min(1,w26[2026-c]/wb[c]) for c in range(1950,2027)]+[w99[72]/wb[2027]])
for _,r in D.iterrows():
    n=NAMES.get(r['name'],r['name']); v=[alive(int(r.code),c,2027) for c in range(1950,2027)]+[r.s27]; rows.append([('the ' if n in THE else '')+n,n]+v)
rows=[rows[0]]+sorted(rows[1:],key=lambda x:x[1].replace('É','E').replace('Å','A'))
long=[r[1] for r in rows if '(' in r[1] or ',' in r[1]]; print('odd names:',long,len(rows))
S=[[r[1],1 if r[0].startswith('the ') else 0,''.join(A[int(round(100*x))] for x in r[2:])] for r in rows]
json.dump({'a':A,'c':S},open('out/table.json','w'),ensure_ascii=False,separators=(',',':'))
W=[int(round(100*x)) for x in rows[0][2:]]; print('world',W); u=[r for r in rows if r[1]=='United States'][0]; print('US',[int(round(100*x)) for x in u[2:]])
pd.DataFrame([[r[1]]+[round(100*x,1) for x in r[2:]] for r in rows],columns=['Country or area']+[f'Born {y}' for y in range(1950,2027)]+['Born 2027, on track to see 2100']).to_csv('out/by_birth_year.csv',index=False)
import os; print(os.path.getsize('out/table.json'))
