from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseNotAllowed
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from .models import Passenger, Trip, Route, CrewAssignment, Station, Train, Employee, Booking
from .forms import PassengerForm, StationForm, RouteForm, TrainForm, EmployeeForm, TripForm, CrewAssignmentForm, BookingForm
import json

def index(request):
    created = request.GET.get('created')
    return render(request, 'eurostar/index.html', {'created': created})

def view_passengers(request):
    passengers = Passenger.objects.all()
    passengers_data = []
    for passenger in passengers:
        passengers_data.append({
            'passenger_id': passenger.passenger_id,
            'first_name': passenger.first_name,
            'last_name': passenger.last_name,
            'dob': passenger.dob.strftime('%Y-%m-%d'),
            'passenger_type': passenger.passenger_type
        })
    return JsonResponse({'passengers': passengers_data})

@csrf_exempt
def query_employee_trips(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            employee_id = data.get('employee_id')
            
            if not employee_id:
                return JsonResponse({'error': 'Missing employee_id'}, status=400)
            
            # Query trips for the employee
            assignments = CrewAssignment.objects.filter(employee_id=employee_id).select_related('trip__route')
            
            trips_data = []
            for assignment in assignments:
                trips_data.append({
                    'trip_id': assignment.trip.trip_id,
                    'departure_time': assignment.trip.departure_time.strftime('%Y-%m-%d %H:%M'),
                    'arrival_time': assignment.trip.arrival_time.strftime('%Y-%m-%d %H:%M'),
                    'route_name': assignment.trip.route.route_name,
                    'assigned_role': assignment.assigned_role
                })
            
            return JsonResponse({'trips': trips_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Only POST allowed'}, status=405)

@csrf_exempt
def query_passenger_bookings(request):
    """查询乘客的所有订票记录"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            passenger_id = data.get('passenger_id')
            if not passenger_id:
                return JsonResponse({'error': 'Missing passenger_id'}, status=400)
            
            bookings = Booking.objects.filter(passenger_id=passenger_id).select_related('trip__route')
            bookings_data = []
            for b in bookings:
                bookings_data.append({
                    'booking_id': b.booking_id,
                    'booking_date': b.booking_date.strftime('%Y-%m-%d %H:%M'),
                    'travel_class': b.travel_class,
                    'seat_number': b.seat_number,
                    'trip_id': b.trip.trip_id,
                    'route_name': b.trip.route.route_name,
                    'departure_time': b.trip.departure_time.strftime('%Y-%m-%d %H:%M'),
                })
            return JsonResponse({'bookings': bookings_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)

@csrf_exempt
def query_station_routes(request):
    """查询某车站相关的路线信息"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            station_id = data.get('station_id')
            if not station_id:
                return JsonResponse({'error': 'Missing station_id'}, status=400)
            
            # 简化：返回所有路线（实际应根据Station与Route关系查询）
            routes = Route.objects.all()[:10]
            routes_data = []
            for r in routes:
                routes_data.append({
                    'route_id': r.route_id,
                    'route_name': r.route_name,
                    'base_distance': r.base_distance,
                    'journey_time': r.journey_time.strftime('%H:%M:%S'),
                    'operational_status': r.operational_status
                })
            
            return JsonResponse({'routes': routes_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)

@csrf_exempt
def query_train_trips(request):
    """查询列车的所有行程"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            train_id = data.get('train_id')
            if not train_id:
                return JsonResponse({'error': 'Missing train_id'}, status=400)
            
            trips = Trip.objects.filter(train_id=train_id).select_related('route')
            trips_data = []
            for t in trips:
                trips_data.append({
                    'trip_id': t.trip_id,
                    'departure_time': t.departure_time.strftime('%Y-%m-%d %H:%M'),
                    'arrival_time': t.arrival_time.strftime('%Y-%m-%d %H:%M'),
                    'route_name': t.route.route_name,
                    'price_direct': str(t.price_direct),
                    'price_connecting': str(t.price_connecting),
                })
            return JsonResponse({'trips': trips_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)

@csrf_exempt
def query_route_trips(request):
    """查询路线的所有行程"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            route_id = data.get('route_id')
            if not route_id:
                return JsonResponse({'error': 'Missing route_id'}, status=400)
            
            trips = Trip.objects.filter(route_id=route_id).select_related('train')
            trips_data = []
            for t in trips:
                trips_data.append({
                    'trip_id': t.trip_id,
                    'departure_time': t.departure_time.strftime('%Y-%m-%d %H:%M'),
                    'arrival_time': t.arrival_time.strftime('%Y-%m-%d %H:%M'),
                    'train_model': t.train.train_model,
                    'price_direct': str(t.price_direct),
                })
            return JsonResponse({'trips': trips_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)

def create_passenger(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    form = PassengerForm(request.POST)
    if form.is_valid():
        passenger = form.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'passenger': {
                    'passenger_id': passenger.passenger_id,
                    'first_name': passenger.first_name,
                    'last_name': passenger.last_name,
                    'dob': passenger.dob.strftime('%Y-%m-%d'),
                    'passenger_type': passenger.passenger_type,
                }
            })
        return redirect(f"{reverse('index')}?created=1")
    else:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'errors': form.errors}, status=400)
        # 非 AJAX 情况，返回首页并展示错误（简化：通过查询参数提示）
        return redirect(f"{reverse('index')}?created=0")

def delete_passenger(request, passenger_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    passenger = get_object_or_404(Passenger, pk=passenger_id)
    passenger.delete()
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    return redirect(reverse('index'))

# -------- Stations ---------
def view_stations(request):
    stations = list(Station.objects.values('station_id', 'station_name', 'city', 'country'))
    return JsonResponse({'stations': stations})

def create_station(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = StationForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'station': {
            'station_id': obj.station_id,
            'station_name': obj.station_name,
            'city': obj.city,
            'country': obj.country,
        }})

def delete_station(request, station_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Station, pk=station_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Routes ---------
def view_routes(request):
    routes = list(
        Route.objects.values(
            'route_id',
            'route_name',
            'start_station_id',
            'terminal_station_id',
            'base_distance',
            'journey_time',
            'operational_status',
        )
    )
    return JsonResponse({'routes': routes})

def create_route(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = RouteForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'route': {
            'route_id': obj.route_id,
            'route_name': obj.route_name,
            'start_station_id': obj.start_station_id,
            'terminal_station_id': obj.terminal_station_id,
            'base_distance': obj.base_distance,
            'journey_time': obj.journey_time.strftime('%H:%M:%S'),
            'operational_status': obj.operational_status,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)

def delete_route(request, route_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Route, pk=route_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Trains ---------
def view_trains(request):
    trains = list(Train.objects.values('train_id', 'train_model', 'model_year', 'capacity', 'status'))
    return JsonResponse({'trains': trains})


def create_train(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = TrainForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'train': {
            'train_id': obj.train_id,
            'train_model': obj.train_model,
            'model_year': obj.model_year,
            'capacity': obj.capacity,
            'status': obj.status,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)

def delete_train(request, train_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Train, pk=train_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Employees ---------
def view_employees(request):
    employees = list(
        Employee.objects.values('employee_id', 'first_name', 'last_name', 'hire_date', 'role_type')
    )
    return JsonResponse({'employees': employees})


def create_employee(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = EmployeeForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'employee': {
            'employee_id': obj.employee_id,
            'first_name': obj.first_name,
            'last_name': obj.last_name,
            'hire_date': obj.hire_date.strftime('%Y-%m-%d'),
            'role_type': obj.role_type,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)


def delete_employee(request, employee_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Employee, pk=employee_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Trips ---------
def view_trips(request):
    trips = Trip.objects.select_related('route', 'train').all()
    data = []
    for t in trips:
        data.append({
            'trip_id': t.trip_id,
            'departure_time': t.departure_time.strftime('%Y-%m-%d %H:%M:%S'),
            'arrival_time': t.arrival_time.strftime('%Y-%m-%d %H:%M:%S'),
            'price_direct': str(t.price_direct),
            'price_connecting': str(t.price_connecting),
            'route_id': t.route_id,
            'route_name': t.route.route_name if t.route_id else None,
            'train_id': t.train_id,
            'train_model': t.train.train_model if t.train_id else None,
            'connecting_trip_id': t.connecting_trip_id,
        })
    return JsonResponse({'trips': data})

def create_trip(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = TripForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'trip': {
            'trip_id': obj.trip_id,
            'departure_time': obj.departure_time.strftime('%Y-%m-%d %H:%M:%S'),
            'arrival_time': obj.arrival_time.strftime('%Y-%m-%d %H:%M:%S'),
            'price_direct': str(obj.price_direct),
            'price_connecting': str(obj.price_connecting),
            'route_id': obj.route_id,
            'train_id': obj.train_id,
            'connecting_trip_id': obj.connecting_trip_id,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)

def delete_trip(request, trip_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Trip, pk=trip_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Crew Assignments ---------
def view_crew_assignments(request):
    qs = CrewAssignment.objects.select_related('employee', 'trip')
    data = []
    for a in qs:
        data.append({
            'employee_id': a.employee_id,
            'employee_name': f"{a.employee.first_name} {a.employee.last_name}",
            'trip_id': a.trip_id,
            'assigned_role': a.assigned_role,
        })
    return JsonResponse({'crew_assignments': data})


def create_crew_assignment(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = CrewAssignmentForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'crew_assignment': {
            'employee_id': obj.employee_id,
            'trip_id': obj.trip_id,
            'assigned_role': obj.assigned_role,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)


def delete_crew_assignment(request, employee_id, trip_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(CrewAssignment, employee_id=employee_id, trip_id=trip_id)
    obj.delete()
    return JsonResponse({'success': True})

# -------- Bookings ---------
def view_bookings(request):
    qs = Booking.objects.select_related('passenger', 'trip')
    data = []
    for b in qs:
        data.append({
            'booking_id': b.booking_id,
            'booking_date': b.booking_date.strftime('%Y-%m-%d %H:%M:%S'),
            'travel_class': b.travel_class,
            'seat_number': b.seat_number,
            'passenger_id': b.passenger_id,
            'passenger_name': f"{b.passenger.first_name} {b.passenger.last_name}",
            'trip_id': b.trip_id,
        })
    return JsonResponse({'bookings': data})

def create_booking(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    form = BookingForm(request.POST)
    if form.is_valid():
        obj = form.save()
        return JsonResponse({'success': True, 'booking': {
            'booking_id': obj.booking_id,
            'booking_date': obj.booking_date.strftime('%Y-%m-%d %H:%M:%S') if obj.booking_date else '',
            'travel_class': obj.travel_class,
            'seat_number': obj.seat_number,
            'passenger_id': obj.passenger_id,
            'trip_id': obj.trip_id,
        }})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)

def delete_booking(request, booking_id):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    obj = get_object_or_404(Booking, pk=booking_id)
    obj.delete()
    return JsonResponse({'success': True})
