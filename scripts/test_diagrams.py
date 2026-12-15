"""Check the examples behind the diagrams, independently of their layout."""
from itertools import product
import unittest
import xml.etree.ElementTree as ET

from diagrams import library, vector
from lessons import next_state
from sources import ROOT, records


def labels(key, language=0):
    return [n.text for n in ET.fromstring(vector(key, language)).iter('{http://www.w3.org/2000/svg}text')]


def latch_inputs(design, en, q, r):
    """Evaluate the two single-cube latch fixtures used in the handbook."""
    lines = (ROOT/'examples/flows'/(design+'.blif')).read_text(encoding='ascii').splitlines()
    signals = {'en':en, 'q':q, 'r':r}
    for i, line in enumerate(lines):
        if line.startswith('.names '):
            *names, output = line.split()[1:]
            cube, bit = lines[i+1].split()
            assert bit=='1' and len(cube)==len(names)
            signals[output] = int(''.join(str(signals[n]) for n in names)==cube)
    return tuple(signals[s.split()[1]] for s in lines if s.startswith('.latch '))


class DiagramTests(unittest.TestCase):
    def test_latch_equations(self):
        for safe, name in [(False,'bug'),(True,'safe')]:
            for args in product((0,1),repeat=3):
                self.assertEqual(next_state(safe,*args), latch_inputs(name,*args))
        for lang in (0,1):
            self.assertEqual(labels('dsec',lang).count('bad=1'),1)
            self.assertEqual(labels('bmc',lang).count('?'),1)

    def test_and_words(self):
        for lang in (0,1):
            self.assertIn('0x8',labels('gia-print_truth',lang))
            self.assertIn('1000', ''.join(labels('print_kmap',lang)))
            self.assertIn('SAT · 01, 10',labels('prove',lang))
            self.assertIn('UNSAT',labels('prove',lang))
            self.assertIn('SAT · 101',labels('ifraig',lang))

    def test_decomposition(self):
        for a,b,c in product((0,1),repeat=3):
            self.assertEqual((a&b)|(a&c),a&(b|c))
            self.assertEqual((a&b)|(a&(1-b)),a)
        # The example binds the top pin low. The unused eight bits repeat the low byte.
        parity=sum(1<<i for i in range(8) if bin(i).count("1")%2)
        self.assertEqual(parity,0x96)
        for lang in (0,1):
            self.assertIn(f"16'h{parity:02x}{parity:02x}",labels('write_verilog',lang))
            self.assertIn('TT[0] = 0',labels('write_verilog',lang))
            self.assertIn('TT[1] = 1',labels('write_verilog',lang))

    def test_script_order(self):
        aliases={a['name']:a['expansion'] for a in records('aliases')}
        pages=library()['pages']
        for r in records('catalog'):
            if r['group']=='Scripts' and r['tier']!='A':
                flow=pages[r['id']]['flow']
                self.assertEqual('; '.join(p[0] for p in flow), aliases[r['name']])

    def test_bilingual_layouts(self):
        data=library()
        for k,spec in data['pages'].items():
            if 'comparison' in spec:
                self.assertIn(k,data['cases'])
                self.assertNotIn('flow',spec)
                for title,note,left,right in spec['comparison']:
                    self.assertTrue(title and note)
                    self.assertNotEqual(left,right)


if __name__=='__main__':
    unittest.main()
