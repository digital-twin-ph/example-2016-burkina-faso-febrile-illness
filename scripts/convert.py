"""Write the workbook's Data sheet as CSV, and its Legend sheet as a data dictionary, changing no value.

Run from the repository root with an isolated interpreter that has openpyxl:

    python -I scripts/convert.py

source/IMS_DRYAD-2.xlsx is the file Dryad publishes (doi:10.5061/dryad.rjdfn2z9m). Its Data sheet has 914 rows and
129 named columns; two further columns have no name and hold nothing, and are left out. Each cell is written as the
workbook stores it: a whole number as an integer, any other number with the shortest digits that read back to the
same double, text as it is, an empty cell as an empty field. "NA", "N/A" and "SAMPLE MISSING" are text in the file and
stay text.

The dictionary has one row per variable the Legend sheet names: its label is the Legend's explanation, and its
description the Legend's labels, joined. Where the data contradict the Legend, the description says so, with the
evidence; the codes themselves are not changed. A variable the Legend gives codes for ("0: no, 1: yes") is stated as
nominal, categories in no order, so that a step describing it counts its values rather than averaging its codes; every
other variable's scale is left for Fieldwork to read from its values.
"""
import csv
import re
import hashlib
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source" / "IMS_DRYAD-2.xlsx"
DATA = ROOT / "data" / "ims-febrile-illness.csv"
DICTIONARY = ROOT / "data" / "ims-febrile-illness_dictionary.csv"

# What the Legend says that the data, or the study's own papers, contradict. Each is a finding, not a correction.
FINDINGS = {
    "sexe": "The Legend gives 0: male, 1: female, but the data hold 1 (529 rows) and 2 (385 rows), and no 0. Which "
            "of 1 and 2 is which is not stated. The study's paper gives male-to-female ratios of 1.51 under 5 years "
            "and 1.26 from 5 years (Post and others 2021, Table 1); the file's ratios of 1 to 2 are 1.49 and 1.28, "
            "close to those if 1 is male, but that is a reading, not a statement.",
    "CRP_mgdl": "The name and the Legend say mg/dl, but the values (1.56 to 200, median 31.1) are in the range of "
                "milligrams per litre, and the study's paper states its CRP cutoff as 20 mg/L.",
    "Cured": "Code 4, died, is in the Legend; the data hold 50 rows with it.",
    "Parasites_uL_PCR": "Empty in 8 rows, the rows ParasitesmL_PCR gives as \"SAMPLE MISSING\". 0 where no parasite "
                        "was detected. The study counts malaria by PCR above 0.5 parasites per microlitre, or above "
                        "0.05 in a patient who recently took antimalarials (Post and others 2021, S1 Data).",
    "ParasitesmL_PCR": "Stored as text in the workbook, every row: numbers written as text, and \"SAMPLE MISSING\" in 8 "
                       "rows where no sample was left to test. Parasites_uL_PCR holds the same results as numbers.",
    "bloodcultures_conclusion": "\"Negative\", \"No growth\" and \"Contaminant\" mean no pathogen. The study counts "
                                "coagulase-negative staphylococci and gram-positive bacilli as contaminants "
                                "(Post and others 2021, S1 Data).",
    "culture_wbclt": "Whether the first culture bottle flagged positive, contaminants included: 125 rows, of which 33 "
                     "are contaminants, 12 grew nothing and 1 is negative in the conclusion. Not bacteremia.",
}


def cell(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return str(int(value)) if value.is_integer() and abs(value) < 2**53 else repr(value)
    return str(value)


def main() -> int:
    workbook = openpyxl.load_workbook(SOURCE, read_only=True, data_only=True)
    rows = list(workbook["Data"].iter_rows(values_only=True))
    header = rows[0]
    named = [i for i, name in enumerate(header) if name is not None]
    for i, name in enumerate(header):
        if name is None and any(row[i] is not None for row in rows[1:]):
            raise SystemExit(f"column {i + 1} has no name but holds values")
    DATA.parent.mkdir(exist_ok=True)
    with DATA.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow([header[i] for i in named])
        for row in rows[1:]:
            writer.writerow([cell(row[i]) for i in named])

    legend = list(workbook["Legend"].iter_rows(values_only=True))
    variables = [str(header[i]) for i in named]
    described = {}
    for row in legend[1:]:
        if not row or row[0] is None:
            continue
        name = str(row[0]).strip()
        label = "" if row[1] is None else str(row[1]).strip()
        labels = ", ".join(str(x).strip() for x in row[2:] if x is not None and str(x).strip())
        described[name] = (label, labels)
    with DICTIONARY.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["variable", "label", "description", "scale", "source"])
        for name in variables:
            label, labels = described.get(name, ("", ""))
            finding = FINDINGS.get(name, "")
            description = " ".join(part for part in (labels, finding) if part)
            source = "The workbook's Legend sheet" if name in described else "Not in the Legend sheet"
            scale = "nominal" if re.match(r"\s*-?\d+\s*:", labels) else ""
            if scale:
                source += "; nominal because the Legend gives codes"
            if finding:
                source += "; the finding checked against the data and Post and others 2021"
            writer.writerow([name, label, description, scale, source])
    missing = [name for name in variables if name not in described]
    for path in (DATA, DICTIONARY):
        print(f"{path.relative_to(ROOT)}: {path.stat().st_size} bytes, sha256 {hashlib.sha256(path.read_bytes()).hexdigest()}")
    print(f"{len(rows) - 1} rows, {len(named)} columns; not in the Legend: {', '.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
