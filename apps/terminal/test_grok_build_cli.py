import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('grok_build_cli', Path(__file__).with_name('grok_build_cli.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class GrokBuildCliTests(unittest.TestCase):
    def test_prefers_grok_over_agent(self):
        paths = {'grok': '/bin/grok', 'agent': '/bin/agent'}
        self.assertEqual(m.executable(lambda name: paths.get(name)), '/bin/grok')

    def test_falls_back_to_agent(self):
        self.assertEqual(m.executable(lambda name: '/bin/agent' if name == 'agent' else None), '/bin/agent')


if __name__ == '__main__':
    unittest.main()