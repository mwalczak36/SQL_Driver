#SQL Driver Module R2
#Author: Michael Walczak
#Date: 8/15/25

import sqlite3
import csv
import os

class SqlDriver:

    def __init__(self)->object:
        self.__dbConnection = ""
        self.__dbCursor     = ""
        self.__iRows        = 0

    def __getDataType(self, sToCheck:str)->tuple:
        try:     
            if int(sToCheck) == float(sToCheck):
                return int(sToCheck), "int"
        except:
            try:
                    return float(sToCheck), "float" 
            except:
                    if sToCheck in ["True","False"]:
                        return True if sToCheck == "True" else False, "boolean"
                    else: 
                        return sToCheck, "str"

    def connectToDatabase(self, sDatabaseFile:str)->None:
        try:
            self.__dbConnection = sqlite3.connect(sDatabaseFile)
            self.__dbCursor     = self.__dbConnection.cursor()
            print(f"Connected to {sDatabaseFile} Successfully")
        except: print("Error connecting to database")

    def closeConnection(self)->None:
        try:
            self.__dbConnection.close()
        except: print("Error closing connection")

    def displayTable(self, sTableName:str)->None:
        try:
            #self.__dbCursor.execute(f"SELECT * FROM {sTableName}")
            sQuery = f"SELECT * FROM {sTableName}"
            self.__dbCursor.execute(sQuery)
            print(f"Successful: {sQuery}")
            print(f"\nTable: {sTableName}")
            for tupSQLRows in self.__dbCursor.fetchall():
                print(tupSQLRows)
        except: print("Error Displaying Table")

    def createTable(self, sFilePath:str)->None:
        if "\\" in sFilePath:
            sTableName = sFilePath[sFilePath.rfind("\\")+1:sFilePath.find('.')]
        else: 
            sTableName = f"{sFilePath[:sFilePath.find('.')]}"

        print(f"Table Name: {sTableName}")
        print(f"File Path: {sFilePath}")

        lstHeaderRow = []
        lstMainData  = []

        try:
            with open(sFilePath, "r", newline='') as file:
                reader = csv.reader(file, delimiter=",", quotechar='"', skipinitialspace=True)

                # quotechar='"'
                # Specifies that quoted fields are enclosed in double quotes. 
                # This allows fields like "Hi, Mom!" to be treated as a single value 
                # even though there's a comma inside.

                # skipinitialspace=True
                # Tells the reader to ignore spaces after commas 
                # (e.g., treats 1970, 73 as 1970 and 73, not ' 73').
                
                lstHeaderRow = next(reader)

                for row in reader:
                    #if not row:
                        #continue
                    if row == []:
                        #print(row)
                        continue
                    lstMainData.append([column.strip() for column in row])

            columns = []
            for header, dataColumn in zip(lstHeaderRow, lstMainData[0]):
                column_name = header.strip()#.replace('"', '')
                data_type   = self.__getDataType(dataColumn)[1]

                if   data_type == "str":   columns.append(f"'{column_name}' TEXT")
                elif data_type == "int":   columns.append(f"'{column_name}' INTEGER")
                else:                      columns.append(f"'{column_name}' REAL")

            try:
                sCreateTable = f"CREATE TABLE '{sTableName}' ({', '.join(columns)})"

                self.__dbConnection.execute(sCreateTable)
                print(f"Successful: {sCreateTable}")

                #header.strip().replace('"', '')
                columns = [header.strip() for header in lstHeaderRow]
                #print(columns)
                placeholders = ', '.join(['?'] * len(columns))
                column_names = ', '.join([f'"{col}"' for col in columns])
                
                try:
                    sInsert = f"INSERT INTO '{sTableName}' ({column_names}) VALUES ({placeholders})"

                    self.__iRows = 0
                    for row in lstMainData:
                        self.__dbCursor.execute(sInsert, row)
                        #print(sInsert, row)
                        print(f"Successful: {sInsert, row}")
                        self.__iRows += 1

                    self.__dbConnection.commit()
                    print(f"Rows Successfully Parsed: {self.__iRows}")

                except: print("Error Inserting Row")

            except: print("Error Creating Table")

        except: print("Error Opening File")

    def createTables(self, sFolderPath:str)->None:
        print(sFolderPath)
        try:
            for file in os.listdir(sFolderPath):
                file_path = os.path.join(sFolderPath, file)
                self.createTable(file_path)
        except: print("Error Looping thru Folder")

    def executeSQL(self, sQuery:str)->None:
        try:
            if "CREATE" in sQuery:
                self.__dbConnection.execute(sQuery)
                print(f"Successful: {sQuery}")
            elif "INSERT" in sQuery or "DELETE" in sQuery or "DROP" in sQuery:
                self.__dbCursor.execute(sQuery)
                print(f"Successful: {sQuery}")
            elif "SELECT" in sQuery:
                self.__dbCursor.execute(sQuery)
                print(f"Successful: {sQuery}")
                for tupSQLRows in self.__dbCursor.fetchall():
                    print(tupSQLRows)
        except: print("Error Executing Query")


