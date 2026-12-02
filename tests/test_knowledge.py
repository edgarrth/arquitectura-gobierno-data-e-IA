from pathlib import Path
import json,hashlib,subprocess,sys,tempfile,unittest,zipfile
ROOT=Path(__file__).resolve().parents[1]
class KnowledgeTests(unittest.TestCase):
    def test_generated_tables_navigation_and_manifest(self):
        subprocess.run([sys.executable,str(ROOT/'scripts/build_knowledge.py'),'--check'],cwd=ROOT,check=True,capture_output=True)
        m=json.loads((ROOT/'knowledge-manifest.json').read_text());self.assertGreaterEqual(len(m['documents']),60)
        self.assertEqual({d['path'] for d in m['documents']},{p.relative_to(ROOT).as_posix() for p in (ROOT/'docs').rglob('*.md')})
        self.assertEqual(m['framework_hash'],json.loads((ROOT/'framework/manifest.json').read_text())['framework_hash'])
        for d in m['documents']:
            self.assertEqual(hashlib.sha256((ROOT/d['path']).read_bytes()).hexdigest(),d['sha256'])
        for target in json.loads((ROOT/'consolidation-map.json').read_text()).values():self.assertTrue((ROOT/'docs'/target).is_file(),target)
    def test_export_is_data_only(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'knowledge.zip';subprocess.run([sys.executable,str(ROOT/'scripts/build_knowledge.py'),'--check','--out',str(p)],cwd=ROOT,check=True,capture_output=True)
            with zipfile.ZipFile(p) as z:
                self.assertEqual(z.testzip(),None);m=json.loads(z.read('knowledge-manifest.json'));self.assertEqual(set(z.namelist()),{'knowledge-manifest.json',*[d['path'] for d in m['documents']]})
