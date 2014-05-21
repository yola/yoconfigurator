import copy

from ..dicts import MissingValue, DeletedValue, merge_dicts
from querylist import BetterDict

from . import unittest


class BetterDictTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Python < 2.7 compatibility:
        if not hasattr(cls, 'assertIsInstance'):
            cls.assertIsInstance = lambda self, a, b: self.assertTrue(
                isinstance(a, b))

    def test_create(self):
        'ensure that we support all dict creation methods'
        by_attr = BetterDict(one=1, two=2)
        by_dict = BetterDict({'one': 1, 'two': 2})
        by_list = BetterDict([['one', 1], ['two', 2]])
        self.assertEqual(by_attr, by_dict)
        self.assertEqual(by_attr, by_list)

    def test_mutablity(self):
        'ensure that the whole tree is mutable'
        tree = BetterDict({'foo': {'bar': True}})
        self.assertTrue(tree.foo.bar)
        tree.foo.bar = False
        self.assertFalse(tree.foo.bar)

    def test_setdefault(self):
        'ensure that the setdefault works'
        tree = BetterDict({'foo': 'bar'})
        tree.setdefault('baz', {})
        self.assertIsInstance(tree.baz, BetterDict)

    def test_update(self):
        'ensure that update works'
        tree = BetterDict({'foo': 'bar'})
        tree.update({'foo': {}})
        self.assertIsInstance(tree.foo, BetterDict)
        tree.update(bar={})
        self.assertIsInstance(tree.bar, BetterDict)
        tree.update([['baz', {}]])
        self.assertIsInstance(tree.baz, BetterDict)

    def test_deepcopy(self):
        'ensure that BetterDict can be deepcopied'
        tree = BetterDict({'foo': 'bar'})

        copy.deepcopy(tree)


class TestMissingValue(unittest.TestCase):
    def test_dict_access(self):
        d = BetterDict(foo=MissingValue('foo'))
        self.assertRaises(KeyError, d.foo.get, 'bar')
        self.assertRaises(KeyError, lambda x: x.foo['bar'], d)

    def test_attribute_access(self):
        d = BetterDict(foo=MissingValue('foo'))
        self.assertRaises(AttributeError, lambda x: x.foo.bar, d)


class TestMergeDicts(unittest.TestCase):
    def test_merge(self):
        'ensure that the new entries in B are merged into A'
        a = BetterDict(a=1, b=1)
        b = BetterDict(c=1)
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 1)
        self.assertEqual(c.c, 1)

    def test_replacement(self):
        'ensure that the new entries in B replace equivalents in A'
        a = BetterDict(a=1, b=1)
        b = BetterDict(b=2)
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 2)

    def test_sub_merge(self):
        'ensure that a subtree from B is merged with the same subtree in A'
        a = BetterDict(a=1, sub={'c': 1})
        b = BetterDict(b=2, sub={'d': 2})
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 2)
        self.assertEqual(c.sub.c, 1)
        self.assertEqual(c.sub.d, 2)

    def test_sub_replacement(self):
        'ensure that a subtree from B is merged with the same subtree in A'
        a = BetterDict(a=1, sub={'c': 1})
        b = BetterDict(b=2, sub={'c': 2})
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 2)
        self.assertEqual(c.sub.c, 2)

    def test_replace_missing_with_dict(self):
        'ensure that a subtree from B replaces a MissingValue in A'
        a = BetterDict(a=1, sub=MissingValue('sub'))
        b = BetterDict(b=2, sub={'c': 2})
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 2)
        self.assertEqual(c.sub.c, 2)

    def test_unnamed_missing_value(self):
        'ensure that missing values get a name assigned'
        a = BetterDict()
        b = BetterDict(foo=MissingValue())
        c = merge_dicts(a, b)
        self.assertEqual(c.foo.name, 'foo')

    def test_unnamed_missing_value_in_new_tree(self):
        'ensure that missing values in new sub-trees get a name assigned'
        a = BetterDict()
        b = BetterDict(foo={'bar': MissingValue()})
        c = merge_dicts(a, b)
        self.assertEqual(c.foo.bar.name, 'foo.bar')

    def test_merge_lists(self):
        'ensure that leaf lists are merged'
        a = BetterDict(a=1, sub=[1, 2])
        b = BetterDict(b=2, sub=[3, 4])
        c = merge_dicts(a, b)
        self.assertEqual(c.a, 1)
        self.assertEqual(c.b, 2)
        self.assertEqual(c.sub, [1, 2, 3, 4])

    def test_merge_incompatible(self):
        'ensure that the merged items are of the same types'
        a = BetterDict(foo=42)
        b = BetterDict(foo='42')
        self.assertRaises(TypeError, merge_dicts, a, b)
        b = BetterDict(foo={})
        self.assertRaises(TypeError, merge_dicts, a, b)

    def test_replace_none(self):
        'ensure that None can be replaced with another type'
        a = BetterDict(foo=None)
        b = BetterDict(foo='foo')
        c = merge_dicts(a, b)
        self.assertEqual(c, {'foo': 'foo'})

    def test_deltedvalue(self):
        'ensure that deletedvalue deletes values'
        a = BetterDict(foo=42)
        b = BetterDict(foo=DeletedValue())
        c = merge_dicts(a, b)
        self.assertEqual(c, {})
