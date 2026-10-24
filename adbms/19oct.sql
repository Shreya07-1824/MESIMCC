use user1;
select * from customer;

-- Date and rim efunctions

select now() as current_datetime;
alter table customer add column date date;
update customer set date='2024/2/20' where custid=1;
update customer set date='2024/8/24' where custid=2;
update customer set date='2024/10/2' where custid=3;


select * from customer;
alter table customer drop column date;


-- filtering data from tables 
-- where ,select distinct,and,or,not,in,not in,between,like,limit,is null


create database user1; /*just for creating its already created i didnt executed this*/
create table employee(empid int not null primary key,firstnm varchar(15),lastnm varchar(15),gender char,role varchar(15),dept varchar(15),managerid varchar(10));
INSERT INTO employee (empid, firstnm, lastnm, gender, role, dept, managerid)
VALUES
(101, 'Rahul', 'Sharma', 'M', 'Developer', 'IT', '501'),
(102, 'Priya', 'Patil', 'F', 'Tester', 'QA', '501'),
(103, 'Amit', 'Deshmukh', 'M', 'Manager', 'IT', '500'),
(104, 'Sneha', 'Joshi', 'F', 'Analyst', 'HR', '502'),
(105, 'Rohan', 'Kulkarni', 'M', 'Designer', 'IT', '501');

-- Distinct Keyword
-- the distinct keyword removes duplicate rows from the result set that may be produced while querying data from table 
-- when using the distinct clause to provide a column with null values,the distinct clause will only preserv one null value since it considers all null values to be same

select distinct dept from employee order by dept;

-- And operator:logical operator that combines two or more boolean expressions and returns 1,0,or null also used for filtering data whith where clause
select * from employee where role="president" and dept="hr";
select * from employee where role="president" and dept="it";
select * from employee where role="manager" and dept="it";

-- or operator: logical operator that combines two or more expression and return true if either of the expression is true
select * from employee where role="president" or dept="it";

-- in operator:  used to determine if aa value matches any other value in list ,if the value equals any value in list(value1,value2,value3) the in operator returns true othervise returns 0
select * from employee where role in ('president','ceo');
select * from employee where role in ('manager','ceo');

-- not in operator:contrast to in operator

select * from employee where role not in ('manager','ceo');

-- between operator:range,the between column return null if the value ,low,or high is null

alter table employee add experience int;
update  employee set experience=2 where empid=101;
update  employee set experience=4 where empid=102;
update  employee set experience=null where empid=103;
update  employee set experience=5 where empid=104;

select * from employee;
select * from employee where experience between 2 and 10;
select * from employee where experience=5 or experience=10;

-- Like Operator : determines whether or not the string contains the perticular pattern
select * from employee where lastnm like 'j%';

-- limit:used to limit the number of rows return
select * from employee order by experience limit 5;


-- isnull
select * from employee where experience is null; 





 
  



