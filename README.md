# Febrile illness, Nanoro, Burkina Faso, 2016–2017

A Fieldwork worked example, for teaching: a diagnostic accuracy study. It follows 914 patients, children and adults,
admitted with a suspected acute febrile illness to the district hospital in Nanoro, Burkina Faso, from March
2016 to mid-2017. Three malaria tests are read against PCR, and C-reactive protein (CRP) and procalcitonin (PCT) are
read against bacteremia, as the study's authors published the data on Dryad.

| File | What it holds |
| --- | --- |
| `data/ims-febrile-illness.csv` | 914 patients, 129 columns: the workbook's Data sheet, no value changed |
| `data/ims-febrile-illness_dictionary.csv` | Each column described: the workbook's Legend sheet, the 41 coded columns stated as categories, and what the data contradict in the Legend |
| `source/IMS_DRYAD-2.xlsx` | The workbook as Dryad publishes it |
| `fieldwork-project.json.gz` | The Fieldwork project, four workflows (below) |
| `manual.json` | The steps that build the project from an empty canvas, as the Manual tab shows them |
| `scripts/convert.py` | Writes the CSV and the dictionary from the workbook, changing no value |
| `NOTICE.txt`, `provenance.json` | Where the data come from, their terms, and what was done |

**Terms.** The data are CC0, as Dryad publishes them. `LICENSE` (CC0) covers this repository's own files too.

## What the file says that its Legend does not

These are recorded in the dictionary. No value is changed.

- `sexe` holds 1 (529 patients) and 2 (385). The Legend gives 0 for male and 1 for female, and there is no 0. Which
  of 1 and 2 is male is not stated.
- `CRP_mgdl` is in milligrams per litre, whatever its name says. Its values run from 1.56 to 200, and the study's
  cutoff is 20 mg/L.
- `Cured` code 4 means died: 50 patients.
- `Parasites_uL_PCR` is empty for 8 patients. For the same 8, `ParasitesmL_PCR` says "SAMPLE MISSING".
- `CRP_mgdl` and `PCT_ugL` are "NA" for 32 patients.

## The study's definitions

The paper's supplement gives both definitions (Post and others 2021, S1 Data). The workflows apply them as rules.

- **Malaria by PCR:** more than 0.5 parasites per microlitre, or more than 0.05 in a patient who took antimalarials in
  the past two weeks (`pretreatment_malaria` 1 or 2). 333 of the 906 patients with a sample.
- **Bacteremia:** a pathogen grown in blood culture (87 patients), or bacterial PCR positive in a patient diagnosed with
  sepsis, co-infection or HIV with superinfection (29 more), 116 in all. Culture alone, 87, is read as well, as a
  sensitivity check.

**How patients were enrolled is not stated.** The design is declared with enrolment not stated. So sensitivity,
specificity and the likelihood ratios are reported, and the predictive values are withheld: they depend on how common
the condition was among those enrolled.

**The likelihood ratios** say how many times more often a result comes from a patient with the condition than from
one without: LR+ = sensitivity / (1 − specificity), LR− = (1 − sensitivity) / specificity. They do not depend on how
common the condition is, so they can be carried to another clinic's patients.

## The workflows

**1. Who came with a fever, and how long did they stay?** Descriptive statistics of the 914 patients, by age group
(`Age_category` 1, under 5 years, 435 patients; 2, 5 years or older, 479). The dictionary's descriptions are accepted
first, so coded columns are counted by value rather than averaged. Length of stay: median 3 days, 90th percentile
10, 95th percentile 12.

**2. How accurate are two rapid tests and microscopy for malaria, against PCR?** 906 patients with a PCR sample:

| Test | a | b | c | d | Sensitivity, % (95% interval) | Specificity, % (95% interval) | LR+ (95% interval) | LR− (95% interval) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HRP2 rapid test (`malaria_RDT_hrp`) | 301 | 86 | 32 | 487 | 90.4 (86.7 to 93.1) | 85.0 (81.8 to 87.7) | 6.02 (4.94 to 7.34) | 0.11 (0.08 to 0.16) |
| pLDH rapid test (`malaria_RDT_pldh`) | 211 | 10 | 122 | 563 | 63.4 (58.1 to 68.4) | 98.3 (96.8 to 99.0) | 36.31 (19.54 to 67.48) | 0.37 (0.32 to 0.43) |
| Microscopy (`malaria_thick_smear`) | 233 | 7 | 100 | 566 | 70.0 (64.8 to 74.6) | 98.8 (97.5 to 99.4) | 57.28 (27.34 to 120.00) | 0.30 (0.26 to 0.36) |

a: test positive, malaria; b: test positive, no malaria; c: test negative, malaria; d: test negative, no malaria.

**3. Does recent antimalarial treatment change what the rapid tests say?** HRP2, the antigen one rapid test detects,
can stay in the blood for weeks after the parasites are cleared. The same reference, read separately for patients who
took no antimalarials in the past two weeks (`pretreatment_malaria` 0, 600 patients) and for those who did (1 or 2, 306).
The 8 who did not know are in neither group.

| Test | Group | a | b | c | d | Sensitivity, % | Specificity, % | LR+ (95% interval) | LR− (95% interval) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HRP2 | no recent antimalarials | 162 | 55 | 16 | 361 | 91.0 (85.8 to 94.8) | 86.8 (83.2 to 89.7) | 6.88 (5.36 to 8.84) | 0.10 (0.06 to 0.17) |
| HRP2 | antimalarials in the past two weeks | 138 | 30 | 16 | 120 | 89.6 (83.7 to 93.9) | 80.0 (72.7 to 86.1) | 4.48 (3.24 to 6.20) | 0.13 (0.08 to 0.21) |
| pLDH | no recent antimalarials | 133 | 5 | 45 | 411 | 74.7 (67.7 to 80.9) | 98.8 (97.2 to 99.5) | 62.17 (25.90 to 149.19) | 0.26 (0.20 to 0.33) |
| pLDH | antimalarials in the past two weeks | 77 | 4 | 77 | 146 | 50.0 (41.8 to 58.2) | 97.3 (93.3 to 99.3) | 18.75 (7.04 to 49.94) | 0.51 (0.44 to 0.60) |

**4. Can CRP or procalcitonin rule bacteremia in or out?** 882 patients with both measured, 110 of them with
bacteremia. Each cutoff is "at or above" against "below":

| Cutoff | a | b | c | d | Sensitivity, % | Specificity, % | LR+ (95% interval) | LR− (95% interval) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRP 20 mg/L | 94 | 427 | 16 | 345 | 85.5 (77.5 to 91.5) | 44.7 (41.2 to 48.2) | 1.54 (1.40 to 1.71) | 0.33 (0.21 to 0.52) |
| CRP 40 mg/L | 81 | 307 | 29 | 465 | 73.6 (64.4 to 81.6) | 60.2 (56.7 to 63.6) | 1.85 (1.61 to 2.13) | 0.44 (0.32 to 0.60) |
| CRP 80 mg/L | 62 | 164 | 48 | 608 | 56.4 (46.6 to 65.8) | 78.8 (75.7 to 81.5) | 2.65 (2.14 to 3.28) | 0.55 (0.45 to 0.69) |
| PCT 0.5 µg/L | 85 | 409 | 25 | 363 | 77.3 (68.3 to 84.7) | 47.0 (43.5 to 50.5) | 1.46 (1.29 to 1.65) | 0.48 (0.34 to 0.69) |
| PCT 2 µg/L | 58 | 237 | 52 | 535 | 52.7 (43.0 to 62.3) | 69.3 (66.0 to 72.5) | 1.72 (1.40 to 2.11) | 0.68 (0.56 to 0.84) |

The same five cutoffs are read against culture alone in the same workflow.

**Visual figures, Gallery, and Publication draft.** Across all four workflows, eight single-unit charts accompany the
tables and populate the project's **Gallery** (`targets: ['publication', 'gallery']`): admitted patients by clinical
diagnosis (`n = 914`, horizontal bars) and CRP (mg/L) range by diagnosis (`n = 882`, strip plot ordered by median) in
Workflow 1; malaria test sensitivity (%) and LR+ against PCR in Workflow 2; RDT LR+ without versus after recent
antimalarials in Workflow 3; and CRP/PCT sensitivity (%) and LR+ against bacteremia in Workflow 4. Ten source-verified
IMRaD draft notes (marked *Draft for practitioner review*), three structured objectives, citations (Post et al. Dryad
2021; PLoS NTDs 2021), and all Publication draft slots are included in `fieldwork-project.json.gz`.

**How the figures were checked.** Every count above was counted again in Python from `data/ims-febrile-illness.csv`,
and the from-scratch test in Fieldwork checks each one. An interval is exact (Clopper-Pearson) where its denominator is
under 300, and the Wilson score from 300. A likelihood ratio's interval is the Katz log interval of a ratio of two
proportions. The Validation Lab checks all three against scipy and statsmodels (check 70).

## Limits

- **Which of `sexe` 1 and 2 is male is not stated.** The file's ratios of 1 to 2 are close to the paper's
  male-to-female ratios if 1 is male, but that is a reading, not a statement.
- **The rules give the study's definitions as its supplement states them.** They have not been checked against the
  authors' own code.

## Sources

- Post A, Kaboré B, van der Ven A, de Mast Q. Differentiating causes of febrile illness in Burkina Faso: data from an
  accuracy study comparing gold standard culture techniques with a haemocytometry based algorithm (IMS), procalcitonin
  (PCT) and C-reactive protein (CRP). Dryad, 2021. doi:10.5061/dryad.rjdfn2z9m. CC0.
- Post A, Kaboré B, and others. PLoS Neglected Tropical Diseases 2021;15(3):e0009187. doi:10.1371/journal.pntd.0009187.
  Open, CC BY 4.0. Its S1 Data gives the definitions above.
- BMC Medicine 2019, doi:10.1186/s12916-019-1334-5: the article Dryad names as the primary one. Open.
- The trial registration: NCT02669823.
