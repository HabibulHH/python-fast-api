psql -d pythonapp -c "\dt"                              # list tables
psql -d pythonapp -c "SELECT * FROM students ORDER BY id;"   # see all rows
psql -d pythonapp -c "SELECT count(*) FROM students;"        # row count
psql -d pythonapp                                       # open interactive shell (\q to quit)
psql -d pythonapp 