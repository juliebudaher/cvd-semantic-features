"""Download the public NHANES 1999-2010 files and the 2019 public-use linked mortality files used in the study.

Usage: python download_nhanes.py        (files are saved to data/nhanes/)
Then:  python nhanes_prepare.py         (builds data/nhanes_cohort.csv and data/nhanes_flow.csv)
"""
import os
import urllib.request

OUT = "data/nhanes"
CYCLES = {"": 1999, "_B": 2001, "_C": 2003, "_D": 2005, "_E": 2007, "_F": 2009}
COMMON = ["DEMO", "BPX", "BMX", "BPQ", "DIQ", "MCQ", "SMQ"]
EXTRA = {"": ["LAB13", "LAB10"], "_B": ["L13_B", "L10_B"], "_C": ["L13_C", "L10_C"],
         "_D": ["TCHOL_D", "HDL_D", "GHB_D", "PAQ_D"], "_E": ["TCHOL_E", "HDL_E", "GHB_E", "PAQ_E"],
         "_F": ["TCHOL_F", "HDL_F", "GHB_F", "PAQ_F"]}
XPT = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"
MORT = ("https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/"
        "NHANES_{y1}_{y2}_MORT_2019_PUBLIC.dat")


def get(url, path):
    if os.path.exists(path):
        return
    print("downloading", url)
    urllib.request.urlretrieve(url, path)


os.makedirs(OUT, exist_ok=True)
for suffix, year in CYCLES.items():
    for name in [c + suffix for c in COMMON] + EXTRA[suffix]:
        get(XPT.format(year=year, name=name), f"{OUT}/{name}.xpt")
    get(MORT.format(y1=year, y2=year + 1), f"{OUT}/NHANES_{year}_{year + 1}_MORT_2019_PUBLIC.dat")
print("done")
