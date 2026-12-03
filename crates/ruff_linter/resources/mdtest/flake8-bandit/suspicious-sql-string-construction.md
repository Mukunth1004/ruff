# `suspicious-sql-string-construction` (`S608`)

```toml
target-version = "py315"
lint.select = ["S608"]
```

## Single-line SQL construction

Interpolated or concatenated `SELECT` queries are reported for percent formatting, addition,
`.format`, and f-strings.

```py
# snapshot: suspicious-sql-string-construction
query1 = "SELECT %s FROM table" % (var,) # bad
# snapshot: suspicious-sql-string-construction
query2 = "SELECT var FROM " + table
# snapshot: suspicious-sql-string-construction
query3 = "SELECT " + val + " FROM " + table
# snapshot: suspicious-sql-string-construction
query4 = "SELECT {} FROM table;".format(var)
# snapshot: suspicious-sql-string-construction
query5 = f"SELECT * FROM table WHERE var = {var}"
```

```snapshot
error[S608]: Possible SQL injection vector through string-based query construction
 --> src/mdtest_snippet.py:2:10
  |
2 | query1 = "SELECT %s FROM table" % (var,) # bad
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[S608]: Possible SQL injection vector through string-based query construction
 --> src/mdtest_snippet.py:4:10
  |
4 | query2 = "SELECT var FROM " + table
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^


error[S608]: Possible SQL injection vector through string-based query construction
 --> src/mdtest_snippet.py:6:10
  |
6 | query3 = "SELECT " + val + " FROM " + table
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[S608]: Possible SQL injection vector through string-based query construction
 --> src/mdtest_snippet.py:8:10
  |
8 | query4 = "SELECT {} FROM table;".format(var)
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[S608]: Possible SQL injection vector through string-based query construction
  --> src/mdtest_snippet.py:10:10
   |
10 | query5 = f"SELECT * FROM table WHERE var = {var}"
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

The same constructions are checked for `DELETE` queries.

```py
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query6 = "DELETE FROM table WHERE var = %s" % (var,)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query7 = "DELETE FROM table WHERE VAR = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query8 = "DELETE FROM " + table + "WHERE var = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query9 = "DELETE FROM table WHERE var = {}".format(var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query10 = f"DELETE FROM table WHERE var = {var}"
```

`INSERT INTO` queries are checked too.

```py
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query11 = "INSERT INTO table VALUES (%s)" % (var,)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query12 = "INSERT INTO TABLE VALUES (" + var + ")"
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query13 = "INSERT INTO {} VALUES ({})".format(table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query14 = f"INSERT INTO {table} VALUES var = {var}"
```

`UPDATE` queries are also checked.

```py
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query15 = "UPDATE %s SET var = %s" % (table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query16 = "UPDATE " + table + " SET var = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query17 = "UPDATE {} SET var = {}".format(table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query18 = f"UPDATE {table} SET var = {var}"
```

SQL keyword matching is case insensitive.

```py
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query19 = "select %s from table" % (var,)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query20 = "select var from " + table
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query21 = "select " + val + " from " + table
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query22 = "select {} from table;".format(var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query23 = f"select * from table where var = {var}"
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query24 = "delete from table where var = %s" % (var,)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query25 = "delete from table where var = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query26 = "delete from " + table + "where var = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query27 = "delete from table where var = {}".format(var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query28 = f"delete from table where var = {var}"
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query29 = "insert into table values (%s)" % (var,)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query30 = "insert into table values (" + var + ")"
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query31 = "insert into {} values ({})".format(table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query32 = f"insert into {table} values var = {var}"
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query33 = "update %s set var = %s" % (table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query34 = "update " + table + " set var = " + var
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query35 = "update {} set var = {}".format(table, var)
# error: [suspicious-sql-string-construction] "Possible SQL injection vector through string-based query construction"
query36 = f"update {table} set var = {var}"

```
