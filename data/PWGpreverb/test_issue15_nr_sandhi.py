"""Regression tests for issue #15 (PWGpreverb nR sandhi on prefixes).

Run from any directory:
    python3 -m unittest discover -s data/PWGpreverb -p 'test_issue15_*.py'

Positive controls come from preverb1a.py do_apply (MW-attested retroflex
headwords); negative controls are the 29 prefix candidates originally
flagged by the naive prefix-only test in test_nR_pfx.txt.
"""
import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from preverb1a import PreverbSandhi  # noqa: E402
from sandhi_nR import sandhi_nR  # noqa: E402
from test_nR_pfx import evidence_lines, init_preverbs  # noqa: E402


def _table(name):
 with open(os.path.join(HERE, 'preverb1a.py'), encoding='utf-8') as f:
  src = f.read()
 m = re.search(r'%s\s*=\s*\[(.*?)\]' % name, src, re.S)
 return re.findall(r'"([^"]+)"', m.group(1))


class Issue15NrSandhiTest(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.do_apply = _table('do_apply')
  cls.dont_apply = _table('dont_apply')
  cls.recs = init_preverbs(os.path.join(HERE, 'preverb1a.txt'))
  cls.evidence = evidence_lines(cls.recs)
  cls.evidence_by_pair = {}
  for line in cls.evidence:
   head, meta = line.split(' ## ', 1)
   L, hw, pfx, pfxhw, linenum = head.split(':')
   cls.evidence_by_pair.setdefault((pfx, hw), []).append((pfxhw, meta))

 def test_tables_unique_and_disjoint(self):
  self.assertEqual(len(self.do_apply), len(set(self.do_apply)))
  self.assertEqual(len(self.dont_apply), len(set(self.dont_apply)))
  self.assertFalse(set(self.do_apply) & set(self.dont_apply))

 def test_naive_candidate_count(self):
  self.assertEqual(len(self.evidence), 29)
  self.assertEqual(
   set(l.split(' ## ')[0].split(':')[2] for l in self.evidence),
   {'parini', 'parinis', 'paryanu', 'prani', 'pravinis'})

 def test_all_29_issue15_candidates_keep_pwg_spelling(self):
  with open(os.path.join(HERE, 'test_nR_pfx.txt'), encoding='utf-8') as f:
   old_cases = [l.split(' ## ')[0] for l in f]
  self.assertEqual(len(old_cases), 29)
  old_pairs = set()
  for case in old_cases:
   L, hw, pfx, old_pfxhw, linenum = case.split(':')
   pair = '%s-%s' % (pfx, hw)
   old_pairs.add((pfx, hw))
   with self.subTest(pair=pair):
    self.assertIn(pair, self.dont_apply)
    self.assertNotIn(pair, self.do_apply)
    self.assertFalse(PreverbSandhi.nR_sandhi_filter(pfx, hw))
    self.assertNotEqual(sandhi_nR(pfx), pfx)  # naive rule *would* change it
    self.assertIn((pfx, hw), self.evidence_by_pair)
    for pfxhw, meta in self.evidence_by_pair[(pfx, hw)]:
     self.assertIn('verdict=KEEP PWG', meta)
     self.assertNotEqual(pfxhw, sandhi_nR(pfxhw))  # no retroflex 'R'
  # all 29 historical cases still exist in the current headword set
  self.assertEqual(
   old_pairs,
   set((pfx, hw) for pfx, hw in self.evidence_by_pair))

 def test_positive_controls_apply_nr(self):
  for pair, expected in [
   ('pari-nad', 'pariRad'),
   ('pra-nI', 'praRI'),
   ('nis-nij', 'nirRij'),
   ('saMpra-nad', 'saMpraRad'),
   ('ni-snA', 'nizRA'),
  ]:
   with self.subTest(pair=pair):
    pfx, root = pair.split('-')
    self.assertIn(pair, self.do_apply)
    self.assertTrue(PreverbSandhi.nR_sandhi_filter(pfx, root))
    sandhi = PreverbSandhi()
    sandhi.simple_sandhioptions('C')
    self.assertEqual(sandhi.sandhi(pair), expected)

 def test_regeneration_byte_identical(self):
  with tempfile.TemporaryDirectory() as tmp:
   out = os.path.join(tmp, 'preverb1a.txt')
   subprocess.run(
    [sys.executable, os.path.join(HERE, 'preverb1a.py'),
     os.path.join(HERE, 'preverb1.txt'), out],
    stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True)
   with open(out, 'rb') as f:
    actual = f.read()
   with open(os.path.join(HERE, 'preverb1a.txt'), 'rb') as f:
    expected = f.read()
   self.assertEqual(actual, expected)

 def test_context_aware_check_passes(self):
  r = subprocess.run(
   [sys.executable, os.path.join(HERE, 'test_nR_pfx.py'),
    os.path.join(HERE, 'preverb1a.txt'),
    os.path.join(HERE, 'test_nR_pfx_verified.txt'), '--check'],
   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
  self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
  self.assertIn('CHECK PASS', r.stdout)


if __name__ == '__main__':
 unittest.main()
