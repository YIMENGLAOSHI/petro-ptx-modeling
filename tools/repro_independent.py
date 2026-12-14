# -*- coding: utf-8 -*-
"""独立复算：确定性 Halton 低差异序列(区别于原伪随机蒙特卡洛)，同一模型方程。
若 p50 与原实现容差内一致→支持 numerically_reproduced；否则如实报告偏差。"""
import json,os
def _halton(i,base):
    f=1.0;r=0.0
    while i>0:
        f/=base;r+=f*(i%base);i//=base
    return r
def _pts(n,dims,bases=(2,3,5,7,11,13)):
    return [[_halton(i,bases[d]) for d in range(dims)] for i in range(1,n+1)]
def _pct(xs,q):
    xs=sorted(xs);return xs[min(len(xs)-1,int(q*len(xs)))]

def _f(d,u):
    elec,eff,capex,co2=u
    r=d["discount_rate"];n=d["plant_life_y"];af=r*(1+r)**n/((1+r)**n-1)
    hours=d["capacity_factor"]["base"]*8760
    kgy=1.0/eff*1000.0*hours
    return (capex*af+capex*d["fixed_opex_frac_of_capex"])/kgy+eff*elec/1000.0+d["co2_per_kg_fuel_t"]*co2/1000.0

def load():
    p=os.path.join(os.path.dirname(__file__),"..","data","params.example.json")
    return json.load(open(p,encoding="utf-8"))
def main():
    d=load(); N=20000
    rngs=[
    ("elec_price_eur_per_MWh",d["elec_price_eur_per_MWh"]["min"],d["elec_price_eur_per_MWh"]["max"]),\n    ("efuel_eff_kWh_per_kg",d["efuel_eff_kWh_per_kg"]["min"],d["efuel_eff_kWh_per_kg"]["max"]),\n    ("electrolyzer_capex_eur_per_kW",d["electrolyzer_capex_eur_per_kW"]["min"],d["electrolyzer_capex_eur_per_kW"]["max"]),\n    ("co2_cost_eur_per_t",d["co2_cost_eur_per_t"]["min"],d["co2_cost_eur_per_t"]["max"]),\n    ]
    xs=[_f(d,[lo+(hi-lo)*pt[i] for i,(lo,hi) in enumerate(rngs)]) for pt in _pts(N,len(rngs))]
    out={"method":"halton","p10":round(_pct(xs,.10),3),"p50":round(_pct(xs,.50),3),"p90":round(_pct(xs,.90),3),"N":N}
    print(json.dumps(out,ensure_ascii=False,indent=2));return out
if __name__=="__main__":
    main()
