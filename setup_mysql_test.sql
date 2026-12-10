-- Prepares a MySQL server for the AirBnB clone project (testing):
-- database hbnb_test_db and user hbnb_test with the privileges it needs.
-- creates the database only if it does not exist yet
CREATE DATABASE IF NOT EXISTS hbnb_test_db;
-- creates the user only if it does not exist yet
CREATE USER IF NOT EXISTS 'hbnb_test'@'localhost' IDENTIFIED BY 'hbnb_test_pwd';
-- all privileges on hbnb_test_db (and only this database)
GRANT ALL PRIVILEGES ON hbnb_test_db.* TO 'hbnb_test'@'localhost';
-- SELECT privilege on performance_schema (and only this database)
GRANT SELECT ON performance_schema.* TO 'hbnb_test'@'localhost';
-- applies the privilege changes
FLUSH PRIVILEGES;
