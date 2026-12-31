import unittest
from agent import sign, verify

class ApprovalTests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(verify(sign({'id':'1'},'reviewer','key'),'key'))
    def test_tamper(self):
        record=sign({'id':'1'},'reviewer','key')
        record['proposal']['id']='2'
        self.assertFalse(verify(record,'key'))
    def test_wrong_key(self):
        self.assertFalse(verify(sign({},'reviewer','key'),'other'))
    def test_missing_key(self):
        self.assertFalse(verify({},''))
    def test_missing_fields(self):
        self.assertFalse(verify({'signature':'bad'},'key'))
    def test_empty_reviewer(self):
        with self.assertRaises(ValueError): sign({},'', 'key')

if __name__ == '__main__': unittest.main()
