"""Operational profiles are guidance; policy decisions must remain identical."""
import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from build_profiles import load_profiles, validate_profile
from framework import bundled
from framework.registry import plan

class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.pack=bundled();self.profiles=load_profiles(self.pack)
    def test_full_stage_role_coverage(self):
        for name,p in self.profiles.items():
            with self.subTest(profile=name):
                self.assertEqual([s['id'] for s in p['stages']],self.pack['lifecycle']['stages'])
                self.assertGreaterEqual(sum(len(s['activities']) for s in p['stages']),20)
                for s in p['stages']:self.assertTrue(s['entry'] and s['evidence'] and s['exit'] and s['on_gap'] and s['payments_example'])
                self.assertEqual(p['scope'],'operational-guidance-only')
        self.assertEqual(self.profiles['agile']['fast_track']['conditions'],self.profiles['traditional']['fast_track']['conditions'])
    def test_reject_alternate_rules_and_approvals(self):
        changes=[lambda d:d.update(controls=[]),lambda d:d.update(approval_by_tier={}),lambda d:d['canonical_refs'].update(release='custom'),lambda d:d['stages'][0].update(approval='auto'),lambda d:d['stages'][0]['activities'][0].update(role='fake-role'),lambda d:d['fast_track'].update(candidate_tiers=['T1','T4']),lambda d:d['stages'].pop(),lambda d:d.update(policy_refs=['nonexistent'])]
        for change in changes:
            d=copy.deepcopy(self.profiles['traditional']);change(d)
            with self.assertRaises(ValueError):validate_profile(d,self.pack,'traditional')
    def test_payments_and_fast_track_parity(self):
        case=json.loads((ROOT/'examples/payments/case.json').read_text())
        for impact,autonomy,sensitive,prohibited in [(3,'A1',True,False),(1,'A0',False,False),(5,'A4',True,False),(1,'A0',False,True)]:
            c=copy.deepcopy(case);c['assets'][1]['risk_context'].update(impact=impact,autonomy_level=autonomy,sensitive_data=sensitive,prohibited_use=prohibited)
            a=plan(self.pack,dict(c,profile='agile'),'framework');t=plan(self.pack,dict(c,profile='traditional'),'framework')
            self.assertEqual(a.pop('profile'),'agile');self.assertEqual(t.pop('profile'),'traditional');self.assertEqual(a,t)
    def test_profiles_in_manifest_and_navigation(self):
        m=json.loads((ROOT/'knowledge-manifest.json').read_text());paths={d['path'] for d in m['documents']};nav=(ROOT/'mkdocs.yml').read_text()
        for name in ('index','traditional','agile','comparison'):
            p=f'13-perfiles/{name}.md';self.assertIn('docs/'+p,paths);self.assertIn(p,nav)
        self.assertNotIn('docs/13-perfiles/traditional-agile.md',paths)
