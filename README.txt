#Author: Michael Walczak
SqlDriver — Sql database and table creation tool

sqlite3 — interface for SQLite databases
SQL_Driver_ModuleR2 is a module that will create an object out of the SqlDriver class 
and let you execute Sql commands.

Tutorial:

1. Create a new SqlDriver object out of the SqlDriver class. 

from SQL_Driver_ModuleR2 import SqlDriver
myDriver = SqlDriver()

2. Connect to a database file
myDriver.connectToDatabase("Production.db")

3. Create a single table using the createTable method.
myDriver.createTable("grades.csv")

createTable takes 1 required argument - sFilePath
This can be a local path:   createTable("grades.txt")
or it can be a folder path: createTable("C:\Desktop\Python\csvFiles\grades.csv")
(a raw string is preferred)

You can also loop thru a folder and create a table out of each file in the folder 
using the plural version and passing a folder path:
myDriver.createTables("C:\Desktop\Python\csvFiles)

You can also display a table using:
myDriver.displayTable(sTableName)

You can also execute raw sql queries by using:
myDriver.executeSQL(sQuery)
SELECT statements will automatically print out