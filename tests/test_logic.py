import unittest
from src.database import Database
from src.logic import Logistics

class TestLogistics(unittest.TestCase):
    def setUp(self):
        self.db=Database(':memory:'); self.logic=Logistics(self.db)
    def tearDown(self): self.db.close()
    def test_workflow(self):
        for kind in ('U','S'):
            for n in ('1','2'): self.logic.add(kind,n,'Test')
        self.assertEqual(self.logic.peek('U')['order_id'],'U2')
        self.assertEqual(self.logic.peek('S')['order_id'],'S1')
        self.logic.process('S')
        order,stages=self.logic.process('U')
        self.assertEqual(len(stages),4)
        self.assertEqual(self.logic.dispatch()[1][0],'C')
        self.assertEqual(self.logic.dispatch()[1][0],'B')
        self.assertEqual(self.logic.search('U2')['status'],'Dispatched')
        self.assertIsNone(self.logic.search('U'))
    def test_duplicate(self):
        self.logic.add('U','1','Test')
        with self.assertRaises(ValueError): self.logic.add('U','1','Other')

if __name__=='__main__': unittest.main()
