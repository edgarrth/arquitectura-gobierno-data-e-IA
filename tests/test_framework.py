import unittest,tempfile,copy
from pathlib import Path
from framework import *
from framework.registry import execute,plan
class TestFramework(unittest.TestCase):
 def setUp(self): self.p=copy.deepcopy(bundled());self.day='2026-12-01'
 def approved(self,a,purpose='ai-consumption'):
  a['authorization']={'approved_by':'synthetic','approval_ref':'TEST','purpose':purpose,'asset_hash':digest(a),'approved_at':'2026-11-01','valid_until':'2026-12-31'};return a
 def semantic(self,layer='silver'):
  a=self.approved({'id':'source','type':'dataset','layer':layer,'schema':{'columns':[{'name':'id'}]},'authorized_columns':['id'],'quality_ref':'TEST','certification_ref':'TEST' if layer=='gold' else None})
  v=self.approved({'id':'view','type':'dataset','layer':'ai_semantic','owner':'owner','semantic':{'sources':[{'asset_id':'source','layer':layer,'asset_hash':digest(a)}],'access_mode':'read_only','grain':'row','description':'payments','allowed_purposes':['analytics'],'view':'ai_semantic.payments','access_policy_ref':'TEST','columns':[{'name':'id','description':'payment id','classification':'internal','source_asset_id':'source','source_column':'id'}]}},'semantic-publication')
  return a,v,{'source':a,'view':v}
 def test_silver_and_gold(self):
  for layer in ['silver','gold']:
   a,v,reg=self.semantic(layer);self.assertEqual(validate_semantic(v,reg,self.p,self.day)['status'],'PASS');self.assertEqual(len(semantic_context(reg,['view'],self.p,self.day)['assets']),1)
 def test_mutation_invalidates(self):
  a,v,reg=self.semantic();a['authorized_columns']=[];self.assertEqual(validate_semantic(v,reg,self.p,self.day)['status'],'FAIL')
 def test_blocked_layers(self):
  for layer in ['bronze','quarantine','exploratory']:self.assertFalse(flow_check(layer,'ai_semantic',self.p))
 def test_expiry(self):
  a={'id':'exp','layer':'exploratory','owner':'owner','exploratory':{'purpose':'poc','production_consumption':False,'created_at':'2026-11-15','expires_at':'2026-12-15','lineage_ref':'test','deletion_policy_ref':'test','sources':[{'layer':'synthetic','authorization_ref':'test'}]}};self.assertEqual(exploratory_check(a,{},self.p,self.day)['status'],'PASS');self.assertEqual(exploratory_check(a,{},self.p,'2026-12-16')['status'],'FAIL')
 def test_risk_escalation(self):
  c={'impact':1,'autonomy_level':'A4','sensitive_data':False,'critical_financial_decision':False,'irreversible_action':False,'prohibited_use':False};self.assertEqual(risk_classify(c,self.p)['effective_tier'],'T1');c['prohibited_use']=True;self.assertEqual(risk_classify(c,self.p)['effective_tier'],'T0');self.assertEqual(risk_classify({},self.p)['status'],'INCOMPLETE')
 def test_quality(self):
  r=quality_summary([{'status':'FAIL','violations':2,'rows':10},{'status':'FAIL','violations':2,'rows':10}],10,2);self.assertEqual(r['simple'],.8);self.assertEqual(r['acid'],.8);self.assertIsNone(weighted_quality([{'id':'x','weight':1,'score':.5,'coverage':.5}])['score'])
 def test_profiles_same_controls(self):
  a={'assets':[{'id':'a','type':'sql-agent'}]};x=plan(self.p,dict(a,profile='agile'),'framework');y=plan(self.p,dict(a,profile='traditional'),'framework');self.assertEqual(x['assets'],y['assets'])
 def test_no_profile_override(self):
  self.p['profiles']['agile']['controls']=[];self.assertRaises(ValueError,validate,self.p)
 def test_no_production_bypass(self):
  self.p['access_rules'].append({'role':'production-agent','layer':'silver','purpose':'analytics','effect':'allow','policy_id':self.p['policies'][0]['id']});self.assertRaises(ValueError,validate,self.p)
 def test_registry(self):
  with tempfile.TemporaryDirectory() as tmp:
   ws=Path(tmp);self.assertEqual(execute(ws,['status'])['version'],'1.0.0');new=copy.deepcopy(self.p);new['version']='1.1.0';new['data_architecture']['exploratory_ttl_days']['poc']=20;path=ws/'candidate.json';write(path,new);execute(ws,['import','--input',str(path)]);self.assertEqual(execute(ws,['status'])['version'],'1.0.0');execute(ws,['activate','--version','1.1.0']);self.assertEqual(execute(ws,['status'])['version'],'1.1.0');execute(ws,['rollback','--version','1.0.0']);self.assertEqual(execute(ws,['status'])['version'],'1.0.0')
 def test_impact(self):
  a,v,reg=self.semantic();reg['agent']={'sources':['view']};self.assertEqual(dependency_impact(reg,['source']),['agent','view'])
