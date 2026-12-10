#!/usr/bin/python3
""" """
from models.base_model import BaseModel
import unittest
import datetime
from uuid import UUID
import json
import os


DB = os.getenv('HBNB_TYPE_STORAGE') == 'db'


class test_basemodel(unittest.TestCase):
    """ """

    def __init__(self, *args, **kwargs):
        """ """
        super().__init__(*args, **kwargs)
        self.name = 'BaseModel'
        self.value = BaseModel

    def setUp(self):
        """ """
        pass

    def tearDown(self):
        try:
            os.remove('file.json')
        except OSError:
            pass

    def test_default(self):
        """ """
        i = self.value()
        self.assertEqual(type(i), self.value)

    def test_kwargs(self):
        """ """
        i = self.value()
        copy = i.to_dict()
        new = BaseModel(**copy)
        self.assertFalse(new is i)

    def test_kwargs_int(self):
        """ """
        i = self.value()
        copy = i.to_dict()
        copy.update({1: 2})
        with self.assertRaises(TypeError):
            new = BaseModel(**copy)

    @unittest.skipIf(DB, 'file.json is only used by FileStorage')
    def test_save(self):
        """ Testing save """
        i = self.value()
        i.save()
        key = self.name + "." + i.id
        with open('file.json', 'r') as f:
            j = json.load(f)
            self.assertEqual(j[key], i.to_dict())

    def test_str(self):
        """ """
        i = self.value()
        attrs = {k: v for k, v in i.__dict__.items()
                 if k != '_sa_instance_state'}
        self.assertEqual(str(i), '[{}] ({}) {}'.format(self.name, i.id,
                         attrs))

    def test_todict(self):
        """ """
        i = self.value()
        n = i.to_dict()
        self.assertEqual(i.to_dict(), n)

    def test_kwargs_none(self):
        """ """
        n = {None: None}
        with self.assertRaises(TypeError):
            new = self.value(**n)

    def test_kwargs_one(self):
        """ Keys without created_at/updated_at are set as attributes """
        n = {'Name': 'test'}
        new = self.value(**n)
        self.assertEqual(new.Name, 'test')
        self.assertEqual(type(new.created_at), datetime.datetime)
        self.assertEqual(type(new.updated_at), datetime.datetime)

    def test_kwargs_dates_from_strings(self):
        """ Date strings given as kwargs are converted to datetimes """
        i = self.value()
        new = self.value(**i.to_dict())
        self.assertEqual(new.id, i.id)
        self.assertEqual(new.created_at, i.created_at)
        self.assertEqual(new.updated_at, i.updated_at)

    def test_todict_no_sa_instance_state(self):
        """ to_dict never contains _sa_instance_state """
        i = self.value()
        self.assertNotIn('_sa_instance_state', i.to_dict())

    @unittest.skipIf(DB, 'BaseModel is not mapped to a table')
    def test_delete(self):
        """ delete removes the instance from the storage """
        from models import storage
        i = self.value()
        i.save()
        key = self.name + '.' + i.id
        self.assertIn(key, storage.all())
        i.delete()
        self.assertNotIn(key, storage.all())

    def test_id(self):
        """ """
        new = self.value()
        self.assertEqual(type(new.id), str)

    def test_created_at(self):
        """ """
        new = self.value()
        self.assertEqual(type(new.created_at), datetime.datetime)

    def test_updated_at(self):
        """ """
        new = self.value()
        self.assertEqual(type(new.updated_at), datetime.datetime)
        n = new.to_dict()
        new = BaseModel(**n)
        self.assertFalse(new.created_at == new.updated_at)
