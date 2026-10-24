-- joins
create database basic_join;
use basic_join;
create table employee(employee_id int primary key,ename varchar(45));
desc employee;

insert into employee values(101,'shreya'),(102,'sakshi'),(103,'asha'),(104,'kunal');
select * from employee;

create table projects(project_id int primary key,pname varchar(40),employee_id int,foreign key(employee_id) references employee(employee_id));
desc projects;

insert into projects values(1,'project A',101),(2,'project B',102),(3,'project c',101),(4,'project A',103);
update projects set pname='project e' where project_id=4;
insert into projects values(5,'project d',104);
insert into projects values(6,'project e',NUll);#foreign key values can be null

select * from projects;


-- inner join
#matching records from both tables
select * from employee join projects on employee.employee_id=projects.employee_id;

#we create object on tables so that insstead using table name we can use its object
-- both works
select e.ename,p.pname from employee e inner join projects p on e.employee_id=p.employee_id;
select e.ename,p.pname from employee e inner join projects p on  p.employee_id=e.employee_id;


-- left join

select e.employee_id,e.ename,p.pname from employee e left join projects p on e.employee_id=p.employee_id;
#replace table
select e.employee_id,e.ename,p.pname from   projects p left join employee e on e.employee_id=p.employee_id;


-- right join

insert into projects values(7,'project g',103);
insert into projects (project_id,pname)values(8,'project i');

insert into employee values(105,'lata'),(106,'manisha');

select * from employee;
select * from projects;
update projects set pname='project f' where project_id=6;

-- full outer join using union
-- displays all matching and non matching data from both tables
-- for full outer we use union keyword

select * from employee left join projects on employee.employee_id=projects.employee_id 
union
select * from employee right join projects on employee.employee_id=projects.employee_id ;

select ename,pname from employee left join projects on employee.employee_id=projects.employee_id where projects.employee_id is not null;  
select ename,pname from employee left join projects on employee.employee_id=projects.employee_id where projects.employee_id is  null;  



 