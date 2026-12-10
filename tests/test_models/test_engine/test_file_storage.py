#!/usr/bin/python3
""" Module for testing file storage"""
import unittest
from models.base_model import BaseModel
from models.state import State
from models.city import City
from models import storage
import os


@unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                 'FileStorage only')
class test_fileStorage(unittest.TestCase):
    """ Class to test the file storage method """

    def setUp(self):
        """ Set up test environment """
        del_list = []
        for key in storage._FileStorage__objects.keys():
            del_list.append(key)
        for key in del_list:
            del storage._FileStorage__objects[key]

    def tearDown(self):
        """ Remove storage file at end of tests """
        try:
            os.remove('file.json')
        except OSError:
            pass

    def test_obj_list_empty(self):
        """ __objects is initially empty """
        self.assertEqual(len(storage.all()), 0)

    def test_new(self):
        """ New object is correctly added to __objects """
        new = BaseModel()
        storage.new(new)
        self.assertIn('BaseModel.' + new.id, storage.all())
        self.assertTrue(storage.all()['BaseModel.' + new.id] is new)

    def test_all(self):
        """ __objects is properly returned """
        new = BaseModel()
        temp = storage.all()
        self.assertIsInstance(temp, dict)

    def test_base_model_instantiation(self):
        """ File is not created, nor object stored, on BaseModel creation """
        new = BaseModel()
        self.assertFalse(os.path.exists('file.json'))
        self.assertNotIn('BaseModel.' + new.id, storage.all())

    def test_empty(self):
        """ Data is saved to file """
        new = BaseModel()
        thing = new.to_dict()
        new.save()
        new2 = BaseModel(**thing)
        self.assertNotEqual(os.path.getsize('file.json'), 0)

    def test_save(self):
        """ FileStorage save method """
        new = BaseModel()
        storage.new(new)
        storage.save()
        self.assertTrue(os.path.exists('file.json'))

    def test_reload(self):
        """ Storage file is successfully loaded to __objects """
        new = BaseModel()
        new.save()
        storage.reload()
        for obj in storage.all().values():
            loaded = obj
        self.assertEqual(new.to_dict()['id'], loaded.to_dict()['id'])

    def test_reload_empty(self):
        """ Load from an empty file """
        with open('file.json', 'w') as f:
            pass
        with self.assertRaises(ValueError):
            storage.reload()

    def test_reload_from_nonexistent(self):
        """ Nothing happens if file does not exist """
        self.assertEqual(storage.reload(), None)

    def test_base_model_save(self):
        """ BaseModel save method calls storage save """
        new = BaseModel()
        new.save()
        self.assertTrue(os.path.exists('file.json'))

    def test_type_path(self):
        """ Confirm __file_path is string """
        self.assertEqual(type(storage._FileStorage__file_path), str)

    def test_type_objects(self):
        """ Confirm __objects is a dict """
        self.assertEqual(type(storage.all()), dict)

    def test_key_format(self):
        """ Key is properly formatted """
        new = BaseModel()
        new.save()
        _id = new.to_dict()['id']
        for key in storage.all().keys():
            temp = key
        self.assertEqual(temp, 'BaseModel' + '.' + _id)

    def test_storage_var_created(self):
        """ FileStorage object storage created """
        from models.engine.file_storage import FileStorage
        self.assertEqual(type(storage), FileStorage)

    def test_all_with_class(self):
        """ all(cls) only returns objects of that class """
        state = State(name="California")
        state.save()
        base = BaseModel()
        base.save()
        self.assertEqual(list(storage.all(State).keys()),
                         ['State.' + state.id])
        self.assertEqual(list(storage.all(BaseModel).keys()),
                         ['BaseModel.' + base.id])
        self.assertEqual(len(storage.all()), 2)

    def test_delete(self):
        """ delete removes the object from __objects """
        state = State(name="California")
        state.save()
        other = State(name="Nevada")
        other.save()
        storage.delete(state)
        self.assertNotIn('State.' + state.id, storage.all())
        self.assertIn('State.' + other.id, storage.all())

    def test_delete_none(self):
        """ delete(None) does nothing """
        state = State(name="California")
        state.save()
        storage.delete(None)
        storage.delete()
        self.assertEqual(len(storage.all()), 1)

    def test_delete_not_stored(self):
        """ delete of an object that is not stored does nothing """
        state = State(name="California")
        storage.delete(state)
        self.assertEqual(len(storage.all()), 0)

    def test_state_cities(self):
        """ FileStorage relationship: State.cities """
        state = State(name="California")
        state.save()
        city = City(state_id=state.id, name="San Francisco")
        city.save()
        other = City(state_id="other", name="Elsewhere")
        other.save()
        self.assertEqual(state.cities, [city])
