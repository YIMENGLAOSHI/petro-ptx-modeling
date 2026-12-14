# -*- coding: utf-8 -*-
"""LCOx(e-fuel 平准成本) 可复算脚手架。纯 stdlib，固定种子。
判据(预登记)：报 p10/p50/p90 分布，不报单点(防 SID-F8 基率平原)；
对照=化石基线；参数全占位，结论仅演示脚手架可运行性。"""
import json,math,random,sys,os,statistics
def load():
    p=os.path.join(os.path.dirname(__file__),"..","data","params.example.json")
    return json.load(open(p,encoding="utf-8"))
def capex_annuity_per_kg(d):
    # 每 kW 电解→按效率折 kg/h，年运行小时=CF*8760
    kg_per_h_per_kW = 1.0/ d["efuel_eff_kWh_per_kg"]["base"]*1000.0  # kg/h per kW(近似,用base)
    # 用运行小时摊 CAPEX：年金因子
    r=d["discount_rate"]; n=d["plant_life_y"]
    af = r*(1+r)**n/((1+r)**n-1)
    hours=d["capacity_factor"]["base"]*8760
    capex_per_kW=d["electrolyzer_capex_eur_per_kW"]["base"]
    annual_capex=capex_per_kW*af
    annual_opex=capex_per_kW*d["fixed_opex_frac_of_capex"]
    kg_per_year=kg_per_h_per_kW*hours
    return (annual_capex+annual_opex)/kg_per_year
def one_sample(rng,d):
    elec=rng.uniform(d["elec_price_eur_per_MWh"]["min"],d["elec_price_eur_per_MWh"]["max"])
    eff=rng.uniform(d["efuel_eff_kWh_per_kg"]["min"],d["efuel_eff_kWh_per_kg"]["max"])
    capex=rng.uniform(d["electrolyzer_capex_eur_per_kW"]["min"],d["electrolyzer_capex_eur_per_kW"]["max"])
    co2=rng.uniform(d["co2_cost_eur_per_t"]["min"],d["co2_cost_eur_per_t"]["max"])
    r=d["discount_rate"]; n=d["plant_life_y"]; af=r*(1+r)**n/((1+r)**n-1)
    hours=d["capacity_factor"]["base"]*8760
    kg_per_h_per_kW=1.0/eff*1000.0
    kg_per_year=kg_per_h_per_kW*hours
    ann=(capex*af+capex*d["fixed_opex_frac_of_capex"])/kg_per_year
    var=eff*(elec/1000.0)                      # 电费 €/kg
    co2c=d["co2_per_kg_fuel_t"]*(co2/1000.0)   # 碳成本 €/kg
    return ann+var+co2c
def pct(xs,q):
    xs=sorted(xs); i=min(len(xs)-1,int(q*len(xs))); return xs[i]
def main():
    d=load(); rng=random.Random(d["seed"])
    xs=[one_sample(rng,d) for _ in range(d["n_monte"])]
    out={"p10":round(pct(xs,0.10),2),"p50":round(pct(xs,0.50),2),
         "p90":round(pct(xs,0.90),2),"mean":round(statistics.mean(xs),2),
         "baseline_fossil":d["baseline_fossil_jet_eur_per_kg"],
         "baseline_biojet":d["baseline_biojet_eur_per_kg"],
         "n_monte":d["n_monte"],"seed":d["seed"]}
    ratio=out["p50"]/d["baseline_fossil_jet_eur_per_kg"]
    out["verdict"]=("占位参数下 e-fuel p50=%.2f €/kg ≈ 化石基线(%.2f)的 %.1f×；"
                    "参数偏乐观，真实 PtL 公开区间更高——本结论仅演示脚手架可复算性，非事实成本")%(
                    out["p50"],d["baseline_fossil_jet_eur_per_kg"],ratio)
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return out
if __name__=="__main__":
    main()
