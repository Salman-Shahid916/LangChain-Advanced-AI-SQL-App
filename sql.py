# we will create sqllite3 database locally
# we will inside some initial data (like student table)
# confirm that the table is created and the rows are inserted
# prepare the DB we can later query it with langchain

import sqlite3

# create a student.db with a student table
connection = sqlite3.connect("student.db")

# create a cursor object
cursor = connection.cursor()

# define SQL statement to create a table (if not exists)
table_info = '''
CREATE TABLE IF NOT EXISTS STUDENT(
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INTEGER
);
'''

# execute table creation
cursor.execute(table_info)

# this execution with create STUDENTS table
cursor.execute(table_info)

# we will be inserting some sample records 
cursor.execute("INSERT INTO STUDENT VALUES('Alice0','Data Science','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Bob1','Artificial Intelligence','B',88)")
cursor.execute("INSERT INTO STUDENT VALUES('Charlie2','Machine Learning','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('David3','Cyber Security','C',76)")
cursor.execute("INSERT INTO STUDENT VALUES('Emma4','Cloud Computing','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Fiona5','Web Development','A',90)")
cursor.execute("INSERT INTO STUDENT VALUES('George6','Database Systems','B',82)")
cursor.execute("INSERT INTO STUDENT VALUES('Hannah7','Computer Vision','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Ian8','Natural Language Processing','C',73)")
cursor.execute("INSERT INTO STUDENT VALUES('Julia9','Software Engineering','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Kevin10','Data Science','A',93)")
cursor.execute("INSERT INTO STUDENT VALUES('Laura11','Cyber Security','B',81)")
cursor.execute("INSERT INTO STUDENT VALUES('Michael12','Machine Learning','A',97)")
cursor.execute("INSERT INTO STUDENT VALUES('Nina13','Artificial Intelligence','C',75)")
cursor.execute("INSERT INTO STUDENT VALUES('Oliver14','Database Systems','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Paula15','Cloud Computing','A',90)")
cursor.execute("INSERT INTO STUDENT VALUES('Quinn16','Computer Vision','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('Rachel17','Web Development','B',83)")
cursor.execute("INSERT INTO STUDENT VALUES('Sam18','Software Engineering','C',72)")
cursor.execute("INSERT INTO STUDENT VALUES('Tina19','Natural Language Processing','B',86)")
cursor.execute("INSERT INTO STUDENT VALUES('Uma20','Data Science','A',94)")
cursor.execute("INSERT INTO STUDENT VALUES('Victor21','Cyber Security','C',70)")
cursor.execute("INSERT INTO STUDENT VALUES('Wendy22','Artificial Intelligence','A',91)")
cursor.execute("INSERT INTO STUDENT VALUES('Xander23','Machine Learning','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Yara24','Computer Vision','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Zane25','Database Systems','C',74)")
cursor.execute("INSERT INTO STUDENT VALUES('Alice26','Cloud Computing','B',88)")
cursor.execute("INSERT INTO STUDENT VALUES('Bob27','Data Science','A',93)")
cursor.execute("INSERT INTO STUDENT VALUES('Charlie28','Web Development','C',71)")
cursor.execute("INSERT INTO STUDENT VALUES('David29','Software Engineering','B',82)")
cursor.execute("INSERT INTO STUDENT VALUES('Emma30','Natural Language Processing','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Fiona31','Machine Learning','B',87)")
cursor.execute("INSERT INTO STUDENT VALUES('George32','Artificial Intelligence','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('Hannah33','Computer Vision','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Ian34','Cyber Security','C',73)")
cursor.execute("INSERT INTO STUDENT VALUES('Julia35','Data Science','A',97)")
cursor.execute("INSERT INTO STUDENT VALUES('Kevin36','Web Development','B',86)")
cursor.execute("INSERT INTO STUDENT VALUES('Laura37','Software Engineering','C',75)")
cursor.execute("INSERT INTO STUDENT VALUES('Michael38','Cloud Computing','A',94)")
cursor.execute("INSERT INTO STUDENT VALUES('Nina39','Database Systems','B',83)")
cursor.execute("INSERT INTO STUDENT VALUES('Oliver40','Natural Language Processing','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Paula41','Artificial Intelligence','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Quinn42','Machine Learning','A',93)")
cursor.execute("INSERT INTO STUDENT VALUES('Rachel43','Cyber Security','C',70)")
cursor.execute("INSERT INTO STUDENT VALUES('Sam44','Data Science','B',88)")
cursor.execute("INSERT INTO STUDENT VALUES('Tina45','Web Development','A',91)")
cursor.execute("INSERT INTO STUDENT VALUES('Uma46','Computer Vision','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Victor47','Cloud Computing','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Wendy48','Software Engineering','C',76)")
cursor.execute("INSERT INTO STUDENT VALUES('Xander49','Database Systems','B',83)")
cursor.execute("INSERT INTO STUDENT VALUES('Yara50','Natural Language Processing','A',94)")
cursor.execute("INSERT INTO STUDENT VALUES('Zane51','Artificial Intelligence','C',72)")
cursor.execute("INSERT INTO STUDENT VALUES('Alice52','Machine Learning','B',87)")
cursor.execute("INSERT INTO STUDENT VALUES('Bob53','Cyber Security','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('Charlie54','Data Science','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('David55','Computer Vision','C',74)")
cursor.execute("INSERT INTO STUDENT VALUES('Emma56','Web Development','A',90)")
cursor.execute("INSERT INTO STUDENT VALUES('Fiona57','Software Engineering','B',82)")
cursor.execute("INSERT INTO STUDENT VALUES('George58','Cloud Computing','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Hannah59','Artificial Intelligence','C',71)")
cursor.execute("INSERT INTO STUDENT VALUES('Ian60','Database Systems','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Julia61','Natural Language Processing','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Kevin62','Machine Learning','B',88)")
cursor.execute("INSERT INTO STUDENT VALUES('Laura63','Cyber Security','C',73)")
cursor.execute("INSERT INTO STUDENT VALUES('Michael64','Data Science','A',97)")
cursor.execute("INSERT INTO STUDENT VALUES('Nina65','Computer Vision','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Oliver66','Web Development','C',70)")
cursor.execute("INSERT INTO STUDENT VALUES('Paula67','Cloud Computing','A',93)")
cursor.execute("INSERT INTO STUDENT VALUES('Quinn68','Software Engineering','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Rachel69','Artificial Intelligence','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('Sam70','Database Systems','C',72)")
cursor.execute("INSERT INTO STUDENT VALUES('Tina71','Machine Learning','B',86)")
cursor.execute("INSERT INTO STUDENT VALUES('Uma72','Natural Language Processing','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Victor73','Cyber Security','B',83)")
cursor.execute("INSERT INTO STUDENT VALUES('Wendy74','Data Science','A',94)")
cursor.execute("INSERT INTO STUDENT VALUES('Xander75','Cloud Computing','C',75)")
cursor.execute("INSERT INTO STUDENT VALUES('Yara76','Web Development','B',87)")
cursor.execute("INSERT INTO STUDENT VALUES('Zane77','Computer Vision','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Alice78','Software Engineering','C',71)")
cursor.execute("INSERT INTO STUDENT VALUES('Bob79','Artificial Intelligence','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Charlie80','Database Systems','A',92)")
cursor.execute("INSERT INTO STUDENT VALUES('David81','Data Science','C',73)")
cursor.execute("INSERT INTO STUDENT VALUES('Emma82','Cloud Computing','B',88)")
cursor.execute("INSERT INTO STUDENT VALUES('Fiona83','Machine Learning','A',94)")
cursor.execute("INSERT INTO STUDENT VALUES('George84','Cyber Security','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Hannah85','Natural Language Processing','C',70)")
cursor.execute("INSERT INTO STUDENT VALUES('Ian86','Computer Vision','A',97)")
cursor.execute("INSERT INTO STUDENT VALUES('Julia87','Web Development','B',83)")
cursor.execute("INSERT INTO STUDENT VALUES('Kevin88','Artificial Intelligence','A',91)")
cursor.execute("INSERT INTO STUDENT VALUES('Laura89','Software Engineering','C',74)")
cursor.execute("INSERT INTO STUDENT VALUES('Michael90','Database Systems','B',82)")
cursor.execute("INSERT INTO STUDENT VALUES('Nina91','Cloud Computing','A',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Oliver92','Data Science','C',72)")
cursor.execute("INSERT INTO STUDENT VALUES('Paula93','Machine Learning','B',86)")
cursor.execute("INSERT INTO STUDENT VALUES('Quinn94','Cyber Security','A',93)")
cursor.execute("INSERT INTO STUDENT VALUES('Rachel95','Computer Vision','B',84)")
cursor.execute("INSERT INTO STUDENT VALUES('Sam96','Software Engineering','C',71)")
cursor.execute("INSERT INTO STUDENT VALUES('Tina97','Artificial Intelligence','A',96)")
cursor.execute("INSERT INTO STUDENT VALUES('Uma98','Web Development','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Victor99','Database Systems','A',92)")

## comit changes so they persist

connection.commit()

# (Optional) print out inserted records to confirm
# it will display all records

print("Inserted Records:")
data = cursor.execute('''Select * from STUDENT''')

for row in data:
    print(row)
    
## commited changes now closing the connection
connection.close()