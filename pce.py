"""ACC/AHA 2013 pooled cohort equations (Goff et al., Circulation 2014;129:S49-S73), 10-year ASCVD risk."""
import numpy as np

COEF = {  # (sex, race): dict
    ("F", "W"): dict(age=-29.799, age2=4.884, tc=13.540, age_tc=-3.114, hdl=-13.578, age_hdl=3.149,
                     tsbp=2.019, age_tsbp=0, usbp=1.957, age_usbp=0, smk=7.574, age_smk=-1.665, dm=0.661,
                     s0=0.9665, mean=-29.18),
    ("F", "B"): dict(age=17.114, age2=0, tc=0.940, age_tc=0, hdl=-18.920, age_hdl=4.475,
                     tsbp=29.291, age_tsbp=-6.432, usbp=27.820, age_usbp=-6.087, smk=0.691, age_smk=0, dm=0.874,
                     s0=0.9533, mean=86.61),
    ("M", "W"): dict(age=12.344, age2=0, tc=11.853, age_tc=-2.664, hdl=-7.990, age_hdl=1.769,
                     tsbp=1.797, age_tsbp=0, usbp=1.764, age_usbp=0, smk=7.837, age_smk=-1.795, dm=0.658,
                     s0=0.9144, mean=61.18),
    ("M", "B"): dict(age=2.469, age2=0, tc=0.302, age_tc=0, hdl=-0.307, age_hdl=0,
                     tsbp=1.916, age_tsbp=0, usbp=1.809, age_usbp=0, smk=0.549, age_smk=0, dm=0.645,
                     s0=0.8954, mean=19.54),
}


def pce_risk(age, male, black, tc, hdl, sbp, treated, smoker, diabetes):
    age, tc, hdl, sbp = (np.log(np.asarray(v, float)) for v in (age, tc, hdl, sbp))
    out = np.empty(len(age))
    for (sx, rc), c in COEF.items():
        m = (np.asarray(male) == (sx == "M")) & (np.asarray(black) == (rc == "B"))
        tr = np.asarray(treated)[m]; sm = np.asarray(smoker)[m]; dm = np.asarray(diabetes)[m]
        a, t, h, s = age[m], tc[m], hdl[m], sbp[m]
        x = (c["age"] * a + c["age2"] * a ** 2 + c["tc"] * t + c["age_tc"] * a * t + c["hdl"] * h + c["age_hdl"] * a * h
             + tr * (c["tsbp"] * s + c["age_tsbp"] * a * s) + (1 - tr) * (c["usbp"] * s + c["age_usbp"] * a * s)
             + c["smk"] * sm + c["age_smk"] * a * sm + c["dm"] * dm)
        out[m] = 1 - c["s0"] ** np.exp(x - c["mean"])
    return out


if __name__ == "__main__":
    # Goff et al. 2014 worked example: age 55, TC 213, HDL 50, untreated SBP 120, non-smoker, no diabetes
    # expected 10-year risk: white women 2.1%, African American women 3.0%, white men 5.3%, African American men 6.1%
    for male, black in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        r = pce_risk([55], [male], [black], [213], [50], [120], [0], [0], [0])
        print(("men" if male else "women"), ("AA" if black else "white"), f"{100 * r[0]:.1f}%")
