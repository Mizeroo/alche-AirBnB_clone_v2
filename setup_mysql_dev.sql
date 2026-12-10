-- Prepares a MySQL server for the AirBnB clone project (development):
-- database hbnb_dev_db and user hbnb_dev with the privileges it needs.
-- creates the database only if it does not exist yet
CREATE DATABASE IF NOT EXISTS hbnb_dev_db;
-- creates the user only if it does not exist yet
CREATE USER IF NOT EXISTS 'hbnb_dev'@'localhost' IDENTIFIED BY 'hbnb_dev_pwd';
-- all privileges on hbnb_dev_db (and only this database)
GRANT ALL PRIVILEGES ON hbnb_dev_db.* TO 'hbnb_dev'@'localhost';
-- SELECT privilege on performance_schema (and only this database)
GRANT SELECT ON performance_schema.* TO 'hbnb_dev'@'localhost';
-- applies the privilege changes
FLUSH PRIVILEGES;
