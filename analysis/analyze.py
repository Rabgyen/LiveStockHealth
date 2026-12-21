# Descriptive statistics for the 8 investigations. Run from the project folder.
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R=lambda n: pd.read_csv(f"data/{n}.csv")
def save(t,name):
    t.to_csv(f"outputs/tables/{name}.csv"); print(f"\n## {name}\n{t.round(2).to_string()}")
def fig(s,name,kind="bar",**kw):
    plt.figure(figsize=(7,4)); s.plot(kind=kind,**kw); plt.title(name.replace("_"," ")); plt.tight_layout()
    plt.savefig(f"outputs/figures/{name}.png",dpi=130); plt.close()
def freq(s):
    c=s.value_counts(); return pd.DataFrame({"count":c,"percent":100*c/len(s)})

inv=R("livestock_inventory"); obs=R("animal_health_observations"); cas=R("reported_health_cases")
pro=R("livestock_production_records"); vet=R("veterinary_service_records")
med=R("treatment_and_medicine_records"); pre=R("preventive_health_practices")

# 1 holdings
per=inv.groupby(["species","farmer_id"]).animal_count.sum()
t=per.groupby("species").agg(["count","sum","mean","median","min","max"]); t["pct_farmers"]=100*t["count"]/inv.farmer_id.nunique()
save(t,"1_holdings"); fig(t["sum"],"1_animals_by_species"); print("farmers",inv.farmer_id.nunique())
# 2 reported cases
print("\ncase period",cas.date_first_noticed.min(),cas.date_first_noticed.max())
sp=pd.DataFrame({"at_risk":inv.groupby("species").animal_count.sum(),"animals_sick":cas.groupby("species").animal_id.nunique(),"cases":cas.groupby("species").size()}).fillna(0)
sp["pct_sick"]=100*sp.animals_sick/sp.at_risk; save(sp,"2_reported_sick")
save(freq(cas.reported_category),"2_categories"); fig(cas.reported_category.value_counts(),"2_reported_categories")
save(freq(cas.case_status),"2_status"); save(freq(cas.vet_confirmed),"2_vet_confirmed")
# 3 signs
n=obs.animal_id.nunique(); s=obs.observed_signs.str.split("; ").explode(); s=s[s!="none observed"].value_counts()
save(pd.DataFrame({"count":s,"pct_of_animals":100*s/n}),"3_signs"); fig(s,"3_observed_signs")
print("animals observed",n,"with any sign",(obs.observed_signs!="none observed").sum(),obs.species.unique(),obs.observation_date.unique())
# 4 delay
d=(pd.to_datetime(cas.date_advice_sought)-pd.to_datetime(cas.date_first_noticed)).dt.days
print("\ndelay\n",d.describe(),"\nrange",d.max()-d.min(),"no advice",d.isna().sum())
fig(d.dropna(),"4_days_to_seek_advice","hist",bins=range(0,int(d.max())+2)); save(freq(cas.first_advice_source),"4_first_source")
# 5 production
for m,g in pro.groupby("measure"):
    x=g.groupby(["species","animal_id"]).value.mean().groupby("species").agg(["count","sum","mean","median","min","max","var","std"])
    x["range"]=x["max"]-x["min"]; save(x,f"5_{m}")
    for spn,h in g.groupby("species"):
        fig(h.groupby("animal_id").value.mean(),f"5_{m}_{spn}","box")
# 6 costs
print("\ncost period",vet.date_advice_sought.min(),vet.date_advice_sought.max(),"total",vet.amount_npr.sum())
c=vet.groupby("cost_category").amount_npr.sum(); save(pd.DataFrame({"npr":c,"percent":100*c/c.sum()}),"6_cost_categories"); fig(c,"6_cost_by_category_NPR")
for k in ["farmer_id","animal_id"]:
    a=vet.groupby(k).amount_npr.sum(); print(k,a.describe(),a.max()-a.min())
# 7 services / 8 records
cols=pre.columns[3:]
y=pd.DataFrame({k:pre[k].value_counts() for k in cols}).T.fillna(0); save(100*y/len(pre),"7_8_practices_percent")
fig((100*y["yes"]/len(pre)),"7_8_percent_yes","barh"); print("farms",len(pre))
for k in ["medicine_record","given_under_veterinary_direction","withdrawal_information"]: save(freq(med[k]),"8_"+k)
