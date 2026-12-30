_Created: 30-12-2026 · Last updated: 30-12-2026_

# Issue #15 — nR sandhi on PWGpreverb prefixes: before/after evidence

_Before/after headword evidence for [sanskrit-lexicon/alternateheadwords#15](https://github.com/sanskrit-lexicon/alternateheadwords/issues/15) (PWGpreverb pfx spelling involving nR sandhi)._

## Finding

The 2016 check `test_nR_pfx.py` applied `sandhi_nR()` to an **isolated prefix** and
reported 29 `preverb1a.txt` records as misspelled (`parini` → `pariRi`, `prani` → `praRi`,
`paryanu` → `paryaRu`, `parinis` → `pariRis`, `pravinis` → `praviRis`).

That premise is wrong. As noted in issue #15 (drdhaval2785, citing Aṣṭādhyāyī 8.4.17
`ner gada-nada-pata-pada-ghu-māṅ-meṅ...` and 8.4.14), `n` → `Ṇ` is conditioned by the
**following root**, not by the prefix alone; outside those roots the upasarga is treated
as a separate pada and no retroflexion occurs. funderburkjim confirmed that the
`parini`/`prani` spellings in `preverb1a.txt` agree with MW, and that the goal is
MW concordance via `preverb1b.py`, not blanket regexes on prefixes.

`preverb1a.py` already implements the correct context-sensitive rule through
`PreverbSandhi.nR_sandhi_filter` (`do_apply` = 46 MW-attested prefix+root pairs,
`dont_apply` = 62 pairs, disjoint, duplicates removed). All 29 candidate pairs are in
`dont_apply`, so **0 of the 29 headwords should be changed**.

## Fix

- `preverb1a.py`, `scharfsandhi.py`, `test_nR_pfx.py`: Python 3 port (PY2 `print` /
  `xrange` / implicit relative imports), preserving `preverb1a.txt` byte-for-byte.
- `preverb1a.py`: deduplicated `do_apply` / `dont_apply` (64→46 and 66→62 entries),
  made `nR_sandhi_filter` a `@staticmethod` and documented the 8.4.17 / issue #15 basis.
- `test_nR_pfx.py`: context-aware before/after evidence generator + `--check` mode
  (no longer reports false positives from prefix-only `sandhi_nR`).
- `test_issue15_nr_sandhi.py`: 6 regression tests (29 negative controls, 5 positive
  controls, table hygiene, byte-identical regeneration, `--check` parity).
- `test_nR_pfx_verified.txt`: machine-generated before/after evidence (29 rows).

## Before / after headword table

"Before" = naive prefix-level `sandhi_nR` expectation from issue #15 (would corrupt
the headword); "after" = generated `preverb1a.txt` headword on this branch (PWG/MW
attested, `nR_sandhi_filter = False`). All 29 verdicts are `KEEP PWG`.

| # | prefix | root (`hw`) | naive nR prefix (before) | naive headword (before) | generated headword (after) | verdict |
|---|--------|-------------|--------------------------|-------------------------|----------------------------|---------|
| 1 | `parini` | `as` | `pariRi` | `pariRyas` | `parinyas` | `KEEP PWG` |
| 2 | `paryanu` | `iz` | `paryaRu` | `paryaRviz` | `paryanviz` | `KEEP PWG` |
| 3 | `prani` | `kar` | `praRi` | `praRikar` | `pranikar` | `KEEP PWG` |
| 4 | `prani` | `kunT` | `praRi` | `praRikunT` | `pranikunT` | `KEEP PWG` |
| 5 | `prani` | `Kad` | `praRi` | `praRiKad` | `praniKad` | `KEEP PWG` |
| 6 | `prani` | `KAd` | `praRi` | `praRiKAd` | `praniKAd` | `KEEP PWG` |
| 7 | `parinis` | `ji` | `pariRis` | `pariRirji` | `parinirji` | `KEEP PWG` |
| 8 | `pravinis` | `DU` | `praviRis` | `praviRirDU` | `pravinirDU` | `KEEP PWG` |
| 9 | `parinis` | `nij` | `pariRis` | `pariRirRij` | `parinirnij` | `KEEP PWG` |
| 10 | `paryanu` | `nI` | `paryaRu` | `paryaRunI` | `paryanunI` | `KEEP PWG` |
| 11 | `prani` | `piz` | `praRi` | `praRipiz` | `pranipiz` | `KEEP PWG` |
| 12 | `paryanu` | `banD` | `paryaRu` | `paryaRubanD` | `paryanubanD` | `KEEP PWG` |
| 13 | `prani` | `Bid` | `praRi` | `praRiBid` | `praniBid` | `KEEP PWG` |
| 14 | `prani` | `BU` | `praRi` | `praRiBU` | `praniBU` | `KEEP PWG` |
| 15 | `parinis` | `mA` | `pariRis` | `pariRirmA` | `parinirmA` | `KEEP PWG` |
| 16 | `parinis` | `ci` | `pariRis` | `pariRiSci` | `pariniSci` | `KEEP PWG` |
| 17 | `parinis` | `mA` | `pariRis` | `pariRirmA` | `parinirmA` | `KEEP PWG` |
| 18 | `paryanu` | `yuj` | `paryaRu` | `paryaRuyuj` | `paryanuyuj` | `KEEP PWG` |
| 19 | `parinis` | `luW` | `pariRis` | `pariRirluW` | `parinirluW` | `KEEP PWG` |
| 20 | `parinis` | `vap` | `pariRis` | `pariRirvap` | `parinirvap` | `KEEP PWG` |
| 21 | `parini` | `vart` | `pariRi` | `pariRivart` | `parinivart` | `KEEP PWG` |
| 22 | `parinis` | `vA` | `pariRis` | `pariRirvA` | `parinirvA` | `KEEP PWG` |
| 23 | `parinis` | `vid` | `pariRis` | `pariRirvid` | `parinirvid` | `KEEP PWG` |
| 24 | `parini` | `SnaT` | `pariRi` | `pariRiSnaT` | `pariniSnaT` | `KEEP PWG` |
| 25 | `parini` | `sad` | `pariRi` | `pariRizad` | `parinizad` | `KEEP PWG` |
| 26 | `parini` | `sev` | `pariRi` | `pariRizev` | `parinizev` | `KEEP PWG` |
| 27 | `parini` | `sTA` | `pariRi` | `pariRizWA` | `parinizWA` | `KEEP PWG` |
| 28 | `parinis` | `sTA` | `pariRis` | `pariRiHsTA` | `pariniHsTA` | `KEEP PWG` |
| 29 | `parinis` | `han` | `pariRis` | `pariRirhan` | `parinirhan` | `KEEP PWG` |

## Reproduction

```
cd data/PWGpreverb
python3 preverb1a.py preverb1.txt /tmp/preverb1a.txt > /tmp/preverb1a_log.txt
diff -q preverb1a.txt /tmp/preverb1a.txt          # BYTE-IDENTICAL
python3 test_nR_pfx.py preverb1a.txt test_nR_pfx_verified.txt --check
python3 -m unittest discover -s . -p 'test_issue15_*.py' -v   # 6 tests OK
```

Prefix occurrence counts from `preverb1a.txt` (unchanged from issue #15's summary):
`parini` 6 (`pariRi` 24), `parinis` 11 (`pariRis` 0), `paryanu` 4 (`paryaRu` 0),
`prani` 7 (`praRi` 24), `pravinis` 1 (`praviRis` 0).

_Dr. Mārcis Gasūns_
