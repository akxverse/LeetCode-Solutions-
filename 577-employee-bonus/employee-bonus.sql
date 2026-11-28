# Write your MySQL query statement below
select name,(select bonus
from bonus b
where b.empid= e.empid) as bonus
from employee e
where empid not in (select empid
from bonus
where bonus>=1000)