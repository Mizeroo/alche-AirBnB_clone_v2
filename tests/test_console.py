#!/usr/bin/python3
""" Module for testing the console create command """
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage

DB = os.getenv('HBNB_TYPE_STORAGE') == 'db'
if DB:
    import MySQLdb


@unittest.skipIf(DB, 'FileStorage only')
class TestCreateFileStorage(unittest.TestCase):
    """ Tests of create with parameters using FileStorage """

    def setUp(self):
        """ Empty the storage """
        for key in list(storage.all().keys()):
            del storage.all()[key]

    def tearDown(self):
        """ Remove storage file """
        try:
            os.remove('file.json')
        except OSError:
            pass

    def create(self, line):
        """ Runs a console command and returns what it printed """
        with patch('sys.stdout', new=StringIO()) as out:
            HBNBCommand().onecmd(line)
        return out.getvalue().strip()

    def test_create_no_class(self):
        """ create without a class name """
        self.assertEqual(self.create('create'), "** class name missing **")

    def test_create_bad_class(self):
        """ create with an unknown class """
        self.assertEqual(self.create('create Nope'),
                         "** class doesn't exist **")

    def test_create_string_param(self):
        """ underscores become spaces in string values """
        obj_id = self.create('create State name="My_little_house"')
        self.assertEqual(storage.all()['State.' + obj_id].name,
                         'My little house')

    def test_create_escaped_quote(self):
        """ escaped double quotes are kept in string values """
        obj_id = self.create('create State name="He_said_\\"hi\\""')
        self.assertEqual(storage.all()['State.' + obj_id].name,
                         'He said "hi"')

    def test_create_int_and_float(self):
        """ integers and floats are converted """
        obj_id = self.create('create Place number_rooms=4 '
                             'latitude=37.773972 longitude=-122.431297')
        place = storage.all()['Place.' + obj_id]
        self.assertEqual(place.number_rooms, 4)
        self.assertEqual(place.latitude, 37.773972)
        self.assertEqual(place.longitude, -122.431297)

    def test_create_skips_bad_params(self):
        """ parameters that do not fit the syntax are skipped """
        obj_id = self.create('create Place name="Bad"quote" '
                             'number_rooms=abc nonsense max_guest=3')
        place = storage.all()['Place.' + obj_id]
        attrs = place.to_dict()
        self.assertNotIn('name', attrs)
        self.assertNotIn('number_rooms', attrs)
        self.assertNotIn('nonsense', attrs)
        self.assertEqual(place.max_guest, 3)

    def test_create_saves_to_file(self):
        """ create writes the new object to file.json """
        self.create('create State name="California"')
        self.assertTrue(os.path.exists('file.json'))
        self.assertEqual(self.create('count State'), '1')


@unittest.skipUnless(DB, 'DBStorage only')
class TestCreateDBStorage(unittest.TestCase):
    """ Tests of create using DBStorage, checked with MySQLdb """

    def setUp(self):
        """ Connect directly to MySQL, bypassing SQLAlchemy """
        self.conn = MySQLdb.connect(host=os.getenv('HBNB_MYSQL_HOST'),
                                    user=os.getenv('HBNB_MYSQL_USER'),
                                    passwd=os.getenv('HBNB_MYSQL_PWD'),
                                    db=os.getenv('HBNB_MYSQL_DB'))
        self.conn.autocommit(True)

    def tearDown(self):
        """ Close the connection """
        self.conn.close()

    def count(self, table):
        """ Number of rows in a table """
        cur = self.conn.cursor()
        cur.execute('SELECT COUNT(*) FROM {}'.format(table))
        number = cur.fetchone()[0]
        cur.close()
        return number

    def test_create_state_adds_a_row(self):
        """ create State adds exactly one row to the states table """
        before = self.count('states')
        with patch('sys.stdout', new=StringIO()):
            HBNBCommand().onecmd('create State name="California"')
        self.assertEqual(self.count('states'), before + 1)
