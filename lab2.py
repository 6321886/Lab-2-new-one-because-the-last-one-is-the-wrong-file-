def calculate_height(h0,t):
    g= 9.8
    result = h0-1/2*g*t**2
    return result
h0 = float(input('Enter initial height:'))
t =float(input('Enter time:'))
print(f'The height at {t} seconds is {calculate_height(h0,t)}')

def calculate_car_distance(t):
    speed = 20
    result = speed*time 
    return result
time = float(input('Enter time:'))
print(f'The distance at {t} seconds is {calculate_car_distance(t)}')
