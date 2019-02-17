#!/usr/bin/env python3
import sqlite3
"""
a small sqlite3 database guide
"""

# build up a database connection,
#  so databases are files in sqlite3
connection = sqlite3.connect('my.db')

# create a table
tablename = "mytable"
connection.execute("""create table if not exists {tablename}
                          (column1 string, column2 float, column3 int); """.format(tablename=tablename))

# insert some data in table
for i in range(1, 100):
    connection.execute("""insert into {tablename}
                              values ('{}', '{}', {});""".format("hello" + str(i), 1 / i, i, tablename=tablename))

# there are still more examples of database manipulation possible, e.g. delete values, update
#  or do more complex queries

# and you can do a lot of more complex queries, e.g. natural joins, aggregations, building up indexes,...

# iterate over all stored values in table `tablename`
for row in connection.execute("select * from {tablename};".format(tablename=tablename)):
    print(row)

# aggregate some values
for row in  connection.execute("select avg(column2), max(column3), count(*) from {tablename};".format(tablename=tablename)):
    print(row)

# store all changed data persistent to database
connection.commit()

