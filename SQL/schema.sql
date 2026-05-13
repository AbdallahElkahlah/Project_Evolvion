CREATE TABLE IF NOT EXISTS user_db (
    id INTEGER PRIMARY KEY,
    username VARCHAR(250) NOT NULL, 
    password VARCHAR(250) NOT NULL,
    email VARCHAR(250) NOT NULL,
    firstname VARCHAR(250) NOT NULL, 
    lastname VARCHAR(250) NOT NULL
);

CREATE TABLE IF NOT EXISTS bus_db (
    id_bus INTEGER PRIMARY KEY,
    username_bus VARCHAR(250) NOT NULL, 
    password_bus VARCHAR(250) NOT NULL,
    email_bus VARCHAR(250) NOT NULL,
    firstname_bus VARCHAR(250) NOT NULL, 
    lastname_bus VARCHAR(250) NOT NULL
);