-- W1
select m.membership, count(*) as num_trips, round(sum(t.cost),2) as total_cost
from trips t 
join members m on t.member_id = m.member_id
group by m.membership
order by num_trips desc;

-- W2
select m.first_name, m.last_name, count(*) as num_trips 
from trips t 
join members m on t.member_id = m.member_id
group by m.member_id
having count(*) > 10
order by num_trips desc, m.last_name asc;

-- W3
select t.trip_id, m.last_name, s.name, t.duration_mins 
from trips t 
join members m on t.member_id = m.member_id
join stations s on t.start_station = s.station_id
where t.duration_mins > 60
order by t.duration_mins desc;

-- W4
select s.name, count(*) as num_trips
from trips t 
join stations s on t.start_station = s.station_id
where t.start_time like '2026-11%'
group by s.station_id 
having count(*) > 5
order by num_trips desc, s.name asc;

-- W5
select m.last_name, round(sum(t.cost),2) as total_spent
from trips t 
join members m on t.member_id = m.member_id
join bikes b on t.bike_id = b.bike_id 
where b.bike_type = 'electric'
group by m.member_id
having sum(t.cost) > 50
order by total_spent desc;