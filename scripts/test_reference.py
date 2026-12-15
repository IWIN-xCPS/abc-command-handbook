"""Offline regression checks. No ABC process or browser is needed."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from reference_runs import ROOT, select, snapshot, changed_files, verify_result
from check_core import command_lines, check_output

class ReplayChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records=json.loads((ROOT/'data/evidence/reference.json').read_bytes())

    def test_alias_setup_and_help_effects(self):
        from reference import index
        for lang in ('en','zh'):
            folder=ROOT/'docs'/lang/'commands'
            for name,row in index.items():
                if row['kind']=='script' or name in {'alias','unalias'}:
                    text=(folder/(row['id']+'.md')).read_text(encoding='utf8')
                    self.assertIn('`source abc.rc`',text.split('```',1)[0],(lang,name))
            help_page=(folder/'help.md').read_text(encoding='utf8')
            for term in ('`help -d`','`&if -h`','cmdUtils.c#L599'):
                self.assertIn(term,help_page)

    def test_filter(self):
        for names in ([],['unknown_name'],['bdd','unknown_name'],['read_lib']):
            with self.assertRaises(ValueError):
                select(names)
        self.assertEqual(set(select(['bdd'])),{'bdd'})
        self.assertEqual(set(select()),set(self.records))

    def test_changed_files(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            path=root/'examples'
            path.mkdir()
            (path/'seed').write_bytes(b'x')
            (path/'same').write_bytes(b'x')
            before=snapshot(root)
            (path/'seed').write_bytes(b'y')
            (path/'part.aig').write_bytes(b'aig')
            self.assertEqual(changed_files(root,before),{'examples/part.aig':3,'examples/seed':1})

    def test_missing_results(self):
        for name in ['&divide','faultclasses','&write_truth','bdd','&sat3']:
            row=self.records[name]
            banner='\n'.join(row['output'].splitlines()[:2])
            with self.assertRaises(ValueError):
                verify_result(name,dict(row,output=banner,files={}))
            if row['files']:
                for f in row['files']:
                    for files in ({k:v for k,v in row['files'].items() if k!=f},dict(row['files'],**{f:0})):
                        with self.assertRaises(ValueError):
                            verify_result(name,dict(row,files=files))

    def test_expected_silence(self):
        for name in ['&trace','&mulfind3','|test','&semi','&speci']:
            verify_result(name,self.records[name])

    def test_unstable_export(self):
        with self.assertRaises(ValueError):
            select(['write_book'])
        record=json.loads((ROOT/'data/evidence/write_book.json').read_bytes())
        trials=record['repeated_check']
        assert sum(x['count'] for x in trials['outcomes'])==trials['fresh_processes']
        self.assertTrue(any(x['exit_code'] and x['files_seen']==6 for x in trials['outcomes']))
        self.assertTrue(any(not x['exit_code'] for x in trials['outcomes']))

    def test_contradictory_results(self):
        row=self.records['&sat3']
        with self.assertRaises(ValueError):
            verify_result('&sat3',dict(row,output=row['output'].replace('SATISFIABLE','UNSATISFIABLE',1)))
        rows=json.loads((ROOT/'data/evidence/pilot.json').read_bytes())
        case=next(r for r in rows if r['id']=='balance' and r['example']==1)
        with self.assertRaises(ValueError):
            check_output(('balance',1),command_lines(case),case['output'].replace('are equivalent','are NOT EQUIVALENT'))

if __name__=='__main__':
    unittest.main()
