"""Build the NHANES 1999-2010 cohort with 9-year cardiovascular mortality (public-use linked mortality 2019).

Inclusion: examined adults aged 40-79, eligible for mortality linkage, no self-reported prior CVD
(coronary heart disease, angina, heart attack, heart failure, stroke).
Outcome: death from heart disease (UCOD_LEADING 001) or cerebrovascular disease (005) within 108 months
of the examination; all other participants (alive or non-CVD death) are non-events.
Output: data/nhanes_cohort.csv and data/nhanes_flow.csv
"""
import numpy as np, pandas as pd

D = "data/nhanes"
CYCLES = [("", "1999_2000"), ("_B", "2001_2002"), ("_C", "2003_2004"),
          ("_D", "2005_2006"), ("_E", "2007_2008"), ("_F", "2009_2010")]
LABS = {"": ("LAB13", "LAB10"), "_B": ("L13_B", "L10_B"), "_C": ("L13_C", "L10_C")}
HORIZON = 108  # months


def xpt(name):
    return pd.read_sas(f"{D}/{name}.xpt", format="xport").set_index("SEQN")


def mortality(years):
    rows = []
    for l in open(f"{D}/NHANES_{years}_MORT_2019_PUBLIC.dat").read().splitlines():
        num = lambda s: float(s) if s.strip() not in ("", ".") else np.nan
        rows.append(dict(SEQN=float(l[0:6]), eligstat=num(l[14]), mortstat=num(l[15]),
                         ucod=l[16:19].strip(), permth_exm=num(l[45:48])))
    return pd.DataFrame(rows).set_index("SEQN")


parts, flow = [], []
for s, years in CYCLES:
    demo = xpt(f"DEMO{s}")[["RIDSTATR", "RIAGENDR", "RIDAGEYR", "RIDRETH1"]]
    bpx = xpt(f"BPX{s}")
    sys_cols = [c for c in bpx if c.startswith("BPXSY")]
    dia_cols = [c for c in bpx if c.startswith("BPXDI")]
    dia = bpx[dia_cols].where(bpx[dia_cols] > 1)            # 0 mmHg diastolic readings are not valid
    bp = pd.DataFrame(dict(ap_hi=bpx[sys_cols].where(bpx[sys_cols] > 1).mean(axis=1), ap_lo=dia.mean(axis=1)))
    bmx = xpt(f"BMX{s}")[["BMXBMI"]].rename(columns={"BMXBMI": "bmi"})
    if s in LABS:
        l13, l10 = xpt(LABS[s][0]), xpt(LABS[s][1])
        tc, hdl_df, ghb = l13[["LBXTC"]], l13, l10[["LBXGH"]]
    else:
        tc, hdl_df, ghb = xpt(f"TCHOL{s}")[["LBXTC"]], xpt(f"HDL{s}"), xpt(f"GHB{s}")[["LBXGH"]]
    tc = tc.rename(columns={"LBXTC": "totChol"})
    hdl = hdl_df[[c for c in hdl_df if c in ("LBDHDD", "LBXHDD", "LBDHDL")]].iloc[:, :1]
    hdl.columns = ["hdl"]
    ghb = ghb.rename(columns={"LBXGH": "hba1c"})
    bpq = xpt(f"BPQ{s}")
    diq = xpt(f"DIQ{s}")[["DIQ010"]]
    mcq = xpt(f"MCQ{s}")
    smq = xpt(f"SMQ{s}")
    cvd_cols = ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]
    prior = (mcq[cvd_cols] == 1).any(axis=1).rename("prior_cvd")
    mort = mortality(years)
    d = demo.join([bp, bmx, tc, hdl, ghb, bpq[["BPQ050A", "BPQ020"]], diq, prior,
                   smq.assign(cigs=smq["SMD650"] if "SMD650" in smq else smq["SMD070"])[["SMQ020", "SMQ040", "cigs"]], mort], how="left")
    d["cycle"] = years
    n0 = len(d)
    step = lambda name, mask: (flow.append((years, name, int(mask.sum()))), mask)[1]
    d = d[step("Examined, aged 40-79", (d.RIDSTATR == 2) & d.RIDAGEYR.between(40, 79))]
    d = d[step("Eligible for mortality linkage", d.eligstat == 1)]
    d = d[step("No self-reported prior CVD", d.prior_cvd != True)]
    parts.append(d)

df = pd.concat(parts)
out = pd.DataFrame(index=df.index)
out["age"] = df.RIDAGEYR
out["gender"] = (df.RIAGENDR == 1).astype(int)                  # 1 = male, as in Framingham
out["ap_hi"], out["ap_lo"], out["bmi"] = df.ap_hi, df.ap_lo, df.bmi
out["totChol"], out["hdl"], out["hba1c"] = df.totChol, df.hdl, df.hba1c
out["diabetes"] = ((df.DIQ010 == 1) | (df.hba1c >= 6.5)).astype(float).where(df.DIQ010.notna() | df.hba1c.notna())
out["currentSmoker"] = np.where(df.SMQ020 == 2, 0, np.where(df.SMQ040.isin([1, 2]), 1,
                                np.where(df.SMQ040 == 3, 0, np.nan)))
cigs = df.cigs.where(df.cigs < 777)
out["cigsPerDay"] = np.where(out.currentSmoker == 1, cigs, np.where(out.currentSmoker == 0, 0, np.nan))
out["BPMeds"] = np.where(df.BPQ020 == 2, 0, np.where(df.BPQ050A == 1, 1, np.where(df.BPQ050A == 2, 0,
                         np.where(df.BPQ020 == 1, 0, np.nan))))
out["race"] = df.RIDRETH1                                         # used only for the pooled cohort equations
cvd_death = (df.mortstat == 1) & df.ucod.isin(["001", "005"]) & (df.permth_exm <= HORIZON)
out["cardio"] = cvd_death.astype(int)
out["any_death_9y"] = ((df.mortstat == 1) & (df.permth_exm <= HORIZON)).astype(int)
out["followup_months"] = df.permth_exm
out["cycle"] = df.cycle
needed = ["age", "gender", "ap_hi", "ap_lo", "bmi", "totChol", "hdl", "hba1c", "diabetes",
          "currentSmoker", "cigsPerDay", "BPMeds"]
complete = out[needed].notna().all(axis=1)
flow.append(("all", "Complete on all predictors", int(complete.sum())))
out = out[complete].reset_index()
out.to_csv("data/nhanes_cohort.csv", index=False)
pd.DataFrame(flow, columns=["cycle", "step", "remaining"]).to_csv("data/nhanes_flow.csv", index=False)
print(pd.DataFrame(flow, columns=["cycle", "step", "remaining"]).to_string())
print("n =", len(out), " CVD deaths within 9 years =", out.cardio.sum(), f"({100 * out.cardio.mean():.1f}%)",
      " all deaths =", out.any_death_9y.sum())
print(out.describe().T[["mean", "min", "max"]].round(2))
