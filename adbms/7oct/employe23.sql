create database dbconstrains;
use dbconstrains;
create table employee(empId int not null,fistNAme text,lastName text,empAge int);
desc employee;
insert into employee values(1,'riya','rao',20);

-- table 2
create table employee1(empId int not null,fistNAme text,lastName text,unique(empId));
desc employee1;
insert into employee1 values(1,'ravi','kumar');

-- table 3
create table employee3(empId int not null,firstNAme text,lastName text,empAge int,check(empAge>20) );

alter table employee3 add salary double , add check(salary>=50000);
insert into employee3 values(1,"shreya","patil",21,50000);

-- check constraint can be applied to multipla colums in row

create table employee4(empId int primary key ,firstNAme text,lastName text,empAge int );
insert into employee4 values(null,"shreya","patil",21);

alter table employee4 add salary double;
alter table employee4 add constraint chk_empAge_salary check(empAge>20 and salary>=5000);
desc employee4;

insert into employee4 values(2,'geet','gore',13,6000);
alter table employee4 drop check salary;
-- the above doesnt drp the check constraint of salary column thas why we need to give the name 
alter table employee4 drop check chk_empAge_salary;

-- column if no other value specified we use default ,also default doesnt work on  text datatype 

create table employee5(empId int primary key ,firstNAme text,lastName text,empAge int,department varchar(50) default "operation" );
desc employee5;
insert into employee5(empId,firstNAme,lastName,empAge) values(1,'shreya','patil',21);
select * from employee5;














