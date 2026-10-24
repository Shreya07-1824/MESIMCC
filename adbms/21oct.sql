use user1;
select * from employee;
select count(*) from  employee;
select count(empid) from employee where role="tester"; 
select min(experience) from employee;
select max(experience) from employee;
select avg(experience) from employee;
select sum(experience) from employee;


/*
group by clouse-group by clause divides the set of rows into subgroups depending on column expression or values
-- group by cloause used with aggregate functions 
*/

select dept,count(*) from employee group by dept;
select role,count(*) from employee  group by role;
select gender ,count(*) from employee group by gender; 

/* Having clause:
  each group produced by group by clause is evaluated by having clause  and
  if the result is true ,the row is included in the result set
  --having used cause we cant use where clause with aggregate function
*/

select dept ,sum(experience) as total_exp from employee group by dept having sum(experience)>3;
select role ,sum(experience) as total_exp from employee group by role having sum(experience)>3;

/* que:fetch department wise employee count using having clause and sort the data*/
select dept,count(*) from employee group by dept having count(empid)>=1 order by dept;


