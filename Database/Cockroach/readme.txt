Open browser
    http://localhost:8081/

Open Powershell 1
    PS C:\Users\kccvi> $env:ZONEINFO="C:\Go\lib\time\zoneinfo.zip"
    PS C:\Users\kccvi> cockroach start-single-node --insecure --http-addr=localhost:8081

Open another powershell - CockroachDB SQL shell

    PS C:\Users\kccvi> cockroach sql --insecure
    #
    # Welcome to the CockroachDB SQL shell.
    # All statements must be terminated by a semicolon.
    # To exit, type: \q.
    #
    # Server version: CockroachDB CCL v20.2.3 (x86_64-w64-mingw32, built 2020/12/14 18:43:04, go1.13.14) (same version as client)
    # Cluster ID: e941ee67-fa0f-4edf-ab91-76f52c08b5aa
    #
    # Enter \? for a brief introduction.
    #

    root@:26257/defaultdb> create database school;

    root@:26257/defaultdb> show databases;
    database_name | owner
    ----------------+--------
    defaultdb     | root
    postgres      | root
    system        | node
    school        | node

    (3 rows)

    Time: 4ms total (execution 3ms / network 1ms)
    root@:26257/defaultdb> use school;

    root@:26257/defaultdb> create table students(id UUID PRIMARY KEY DEFAULT gen_random_uuid(), name STRING NOT NULL, age INT, grade STRING);
    CREATE TABLE

    Time: 40ms total (execution 40ms / network 0ms)

    root@:26257/defaultdb> show tables


    root@:26257/defaultdb> INSERT INTO students(name, age, grade) VALUES('John', 15, '9th');
    INSERT 1

    Time: 149ms total (execution 148ms / network 0ms)

    root@:26257/defaultdb> INSERT INTO students(name, age, grade) VALUES('Alice', 14, '10th');
    INSERT 1

    Time: 6ms total (execution 6ms / network 0ms)

    root@:26257/defaultdb> SELECT * FROM students;
                    id                  | name  | age | grade
    ---------------------------------------+-------+-----+--------
    1f32dce6-1333-4ad1-82d1-7f90fcbae776 | John  |  15 | 9th
    cd1bce21-91bf-4404-a838-17d5c685dfd2 | Alice |  14 | 10th
    (2 rows)

    Time: 1ms total (execution 1ms / network 0ms)

    root@:26257/defaultdb>

Distributed Storage Internals
    








Install DBeaver

    Open DBeaver

        If not installed:

        Download DBeaver Community Edition

        Install → Next → Next → Finish