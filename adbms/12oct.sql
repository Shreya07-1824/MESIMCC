-- Transaction Control Language

-- execute multiple query as one transaction  we use syntax begin or start transaction in TCL

-- savepoint:sets savepoint withing a transaction to rollback later
-- Rollback to savepoint: roll backs to specific savepoint without affecting  ear;ier changes

create database TCL;
use TCL;
create table orders(order_id int primary key,customer_name varchar(100),status varchar(50));
desc orders;

begin;
insert into orders values(101,"shreya","completed");
insert into orders values(102,"sakshi","pending");
rollback;
select * from orders;


-- for commit
insert into orders values(101,"shreya","completed");
insert into orders values(102,"sakshi","pending");
commit;
rollback;
select * from orders;

update orders set customer_name="sakshi suryawanshi" where order_id=102;
select * from orders;
rollback;
select * from orders;

set autocommit=0;

-- step1:insert a few records

insert into orders values(103,"tanisha","completed");
insert into orders values(104,"kunal","pending");
savepoint sp1;
select * from orders;

-- updating record 103
update orders set status="pending" where order_id=103;
savepoint sp2;
select * from orders;


rollback to savepoint sp1;
select * from orders;

delete from orders where order_id=103;
select * from orders;
savepoint sp3;

rollback to savepoint sp1;
select * from orders;

rollback to savepoint sp2;
select * from orders;




















  