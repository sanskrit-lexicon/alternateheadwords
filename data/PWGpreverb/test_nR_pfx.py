"""test_nR_pfx.py
   Issue #15: PWGpreverb pfx spelling involving nR sandhi.

   BEFORE (2016): sandhi_nR() was applied to an isolated prefix.  That
   flagged 29 preverb1a.txt records as 'ADJ=', e.g. parini -> pariRi.
   That check is wrong: nR (Astadhyayi 8.4.17) is conditioned by the
   following root, not by the prefix alone, and MW attests which
   prefix+root combinations actually take retroflex 'R'.

   AFTER: evaluate the same 29 candidate prefixes against the full
   prefix+root pair using PreverbSandhi.nR_sandhi_filter, and compare the
   naive nR headword against the generated preverb1a.txt headword.  The
   evidence file carries before/after headword spellings for every
   affected case.

   Usage:
     python3 test_nR_pfx.py preverb1a.txt test_nR_pfx_verified.txt
     python3 test_nR_pfx.py preverb1a.txt test_nR_pfx_verified.txt --check
"""
import sys
import codecs
try:
 from .preverb1a import PreverbSandhi
 from .sandhi_nR import sandhi_nR
except ImportError:  # direct script execution
 from preverb1a import PreverbSandhi
 from sandhi_nR import sandhi_nR


class Preverb(object):
 def __init__(self,line,n):
  line = line.rstrip('\r\n')
  self.line = line # the text
  self.n = n
  (self.L,self.hw,self.pfx,self.pfxhw,self.linenum) = line.split(':')


def init_preverbs(filein):
 f = codecs.open(filein,mode='r')
 recs = []
 n = 0 # count of lines in file
 for line in f:
  n = n + 1
  recs.append(Preverb(line,n))
 f.close()
 return recs


def evidence_lines(preverbrecs):
 """Return before/after evidence for the prefixes naive nR would change."""
 lines = []
 for preverbrec in preverbrecs:
  pfx = preverbrec.pfx
  naive_pfx = sandhi_nR(pfx)
  if naive_pfx == pfx:
   continue
  # naive prefix-level expectation applied to the joined headword (BEFORE)
  naive_headword = sandhi_nR(preverbrec.pfxhw)
  # context-sensitive decision actually taken in preverb1a.py (AFTER)
  nR_applies = PreverbSandhi.nR_sandhi_filter(pfx,preverbrec.hw)
  generated_headword = preverbrec.pfxhw
  verdict = 'APPLY nR' if nR_applies else 'KEEP PWG'
  out = ('%s ## naive_pfx=%s naive_headword=%s generated_headword=%s '
         'nR_applies=%s verdict=%s') % (
          preverbrec.line,naive_pfx,naive_headword,generated_headword,
          nR_applies,verdict)
  lines.append(out)
 return lines


if __name__=="__main__":
 filein = sys.argv[1] # preverb1a.txt
 fileout = sys.argv[2] # before/after evidence
 check = '--check' in sys.argv[3:]
 preverbrecs = init_preverbs(filein)
 lines = evidence_lines(preverbrecs)
 print(len(preverbrecs),"records from",filein)
 print(len(lines),"naive nR prefix candidates",
       sum('verdict=APPLY nR' in l for l in lines),"with nR applied",
       sum('verdict=KEEP PWG' in l for l in lines),"kept as PWG/MW")
 if check:
  expected = codecs.open(fileout,mode='r').read().splitlines()
  if lines != expected:
   sys.exit('CHECK FAILED: %s does not match regenerated evidence' % fileout)
  print('CHECK PASS:',fileout)
 else:
  with codecs.open(fileout,'w',encoding='utf-8') as fout:
   for l in lines:
    fout.write(l + '\n')
  print(len(lines),"cases written to",fileout)
  cases = {}
  nR_prefixes = {}
  for rec in preverbrecs:
   nR_prefixes[rec.pfx] = nR_prefixes.get(rec.pfx,0) + 1
  for rec,l in zip([r for r in preverbrecs if sandhi_nR(r.pfx) != r.pfx],lines):
   cases[rec.pfx] = cases.get(rec.pfx,0) + 1
  for pfx in sorted(cases):
   print(pfx,cases[pfx],sandhi_nR(pfx),"(%d)" % nR_prefixes.get(sandhi_nR(pfx),0))
