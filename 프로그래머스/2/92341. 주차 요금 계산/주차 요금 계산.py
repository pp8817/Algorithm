def to_minutes(time_str):
    hour, minute = map(int, time_str.split(":"))
    return hour*60 + minute

def solution(fees, records):
    in_time = {}
    total_time = {}
    default_time, default_fee, unit_time, unit_fee = fees
    
    for record in records:
        time_str, car_id, inout_type = record.split(" ")
        minutes = to_minutes(time_str)
        
        if inout_type == 'IN':
            in_time[car_id] = minutes
            
        elif inout_type == 'OUT':
            start = in_time.pop(car_id)
            
            total_time[car_id] = total_time.get(car_id, 0) + (minutes - start)
    
    end_of_day = to_minutes("23:59")
    
    for car_id, start_time in in_time.items():
        total_time[car_id] = total_time.get(car_id, 0) + (end_of_day - start_time)
    
    sorted_cars = sorted(total_time.items(), key = lambda x: x[0])
    answer = []
    
    for car_id, fee_time in sorted_cars:
        if fee_time <= default_time:
            answer.append(default_fee)
        else:
            fee = default_fee + ((fee_time - default_time) // unit_time) * unit_fee
            
            if (fee_time - default_time) % unit_time > 0:
                fee += unit_fee
            
            answer.append(fee)
    
    return answer