create database c2w;
use c2w;
CREATE TABLE IF not exists college_data(
	college_id int primary key auto_increment,
    college_name varchar(50) not null,
    university_name varchar(50) not null,
    college_address varchar(50)
);
select * from college_data;
CREATE table if not exists student (
    student_id INT PRIMARY KEY auto_increment,
    student_name VARCHAR(50) not null,
    student_dob date NOT NULL,
    academic_year varchar(20) not null,
    is_active boolean,
    college_id int,
	foreign key (college_id) 
    references college_data(college_id)
    on delete cascade
    on update cascade
);
select * from student;
CREATE TABLE courses(
	course_id int primary key auto_increment,
    course_name varchar(50) not null,
    launch_date date not null,
    is_active boolean,
    course_fees double not null
);


CREATE TABLE IF not exists company_data(
	company_id int primary key auto_increment,
    company_name varchar(50) not null,
    package_range varchar(50),
    job_role varchar(50) not null
);
insert into student(
    student_name,
    student_dob,
    academic_year,
    is_active,
    college_id) values ('aohil','2005-11-28','passout',null,1);
select * from student;

insert into college_data(
    college_name,
    university_name,
    college_address) values("SKN",'sppu','Singhagad');
select * from college_data;


insert into company_data(
    company_name,
    package_range,
    job_role) values ('infosys',120000,'lab ASsistant');
select * from company_data;

-- this is an foreign key addeded to the tablae 
alter table student add company_id int;
alter table student
add constraint company_id
foreign key (company_id)
references company_data(company_id)
on delete cascade
on update cascade;

select * from student;
ALTER USER 'root'@'localhost' IDENTIFIED BY '123';
