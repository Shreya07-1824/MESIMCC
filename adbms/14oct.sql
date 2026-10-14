create database User1;
use User1;
create table customer(custid int ,custname varchar(50),city varchar(15),product varchar(15),price int);
desc customer;

alter table customer add  primary key(custid);
insert into customer values(1,"shreya","pune","mobile",35000),(2,"sakshi","banglore","laptop",65000),(3,"asha","sangli","tab",38000);
select custname,product from customer;


-- we can copy table into another and make clone of table also customer also remains as it is 

create table cloneTable as select * from customer;
select * from cloneTable;
select * from customer;

drop table cloneTable; 

select custname,city from customer where custid=1;
select custname,product,price from customer where price >15000;
select custname,product,price from customer where price <15000;
select * from customer where price>15000;

select * from customer where custid=1;
select * from customer where city="pune";

-- Order by clause by default it sorts in ascending order

select * from customer order by price;
select * from customer order by custid;
select * from customer order by price desc;
select * from customer order by price asc;
select * from customer order by city asc;

-- sorting data order by multiple columns
-- gives priority to first column so nothing changes with remaining columns while sorting

select * from customer order by city,price; 
select * from customer order by price,city;

select * from customer order by city desc,price asc;

-- single row functions
-- 1.caseconversion functions

select upper(custname),lower(product) from customer where custid<3;
alter table customer add lastname varchar(50);
update customer set lastname="patil" where custid<4;
update customer set lastname="suryawanshi" where custid=2;

select * from customer;

-- 2.concat the first name and last name(concat)
select concat(custname,'  ',lastname) as name from customer;   /* here column name changed using 'as'*/

-- use of SUBSTR and INSTR functions
select * from customer;
select substr(custname,1,3) from customer; /*here first index show from where to start and next index shows how much elements to print*/
select instr(custname,'a') as position from customer; /*return position of first occurenece of char*/




 
 






 






 
