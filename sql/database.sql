
use student_task_manager;

create table students
(
std_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mob_no varchar(50),
email varchar(50),
course_name varchar(100),
adm_date date );

insert into students
(
	first_name,
    last_name,
    gender,
    mob_no,
    email,
    course_name,
    adm_date
)
values
(
	'Vaishnavi',
    'Sawul',
    'Female',
    '4348434474',
    'vsahsg@gmail.com',
    'Python',
    curdate()
);

insert into students
(
	first_name,
    last_name,
    gender,
    mob_no,
    email,
    course_name,
    adm_date
)
values
(
	'Vihan',
    'Sawul',
    'Male',
    '8287434474',
    'vihan@gmail.com',
    'Python',
    curdate()
);

insert into students
(
	first_name,
    last_name,
    gender,
    mob_no,
    email,
    course_name,
    adm_date
)
values
(
	'Aarnav',
    'Sawul',
    'Male',
    '9787434474',
    'as329@gmail.com',
    'Python',
    curdate()
);

select * from students;
describe students;

use student_task_manager;


CREATE TABLE attendance
(
	attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    std_id INT,
    attendance_date DATE,
    attendance_status VARCHAR(20),
    remarks TEXT,
    FOREIGN KEY(std_id)
    REFERENCES students(std_id)
);

select * from attendance;

create table tasks
(
	task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100,
    task_description text
);

describe tasks;

create table student_tasks
(
	student_task_id int primary key auto_increment,
    std_id int,
    task_id int,
    marks_obtained int,
    submission_date date,
    submission_status varchar(50),
    remarks text,
    foreign key (std_id)
    references students(std_id),
    foreign key (task_id)
    references tasks(task_id)
    );

describe student_tasks;

show tables;

CREATE TABLE users(
	user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    password VARCHAR(100) NOT NULL,
    full_name VARCHAR(100)
);

INSERT INTO users
(
    username,
    password,
    full_name
)
VALUES
(
	'admin',
    'admin123',
    'Administrator'
);

select * from users;