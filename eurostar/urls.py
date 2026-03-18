from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/passengers/', views.view_passengers, name='view_passengers'),
    path('api/employee-trips/', views.query_employee_trips, name='query_employee_trips'),
    path('passengers/create/', views.create_passenger, name='create_passenger'),
    path('passengers/<int:passenger_id>/delete/', views.delete_passenger, name='delete_passenger'),

    # Stations
    path('api/stations/', views.view_stations, name='view_stations'),
    path('stations/create/', views.create_station, name='create_station'),
    path('stations/<int:station_id>/delete/', views.delete_station, name='delete_station'),

    # Routes
    path('api/routes/', views.view_routes, name='view_routes'),
    path('routes/create/', views.create_route, name='create_route'),
    path('routes/<int:route_id>/delete/', views.delete_route, name='delete_route'),

    # Trains
    path('api/trains/', views.view_trains, name='view_trains'),
    path('trains/create/', views.create_train, name='create_train'),
    path('trains/<int:train_id>/delete/', views.delete_train, name='delete_train'),

    # Employees
    path('api/employees/', views.view_employees, name='view_employees'),
    path('employees/create/', views.create_employee, name='create_employee'),
    path('employees/<int:employee_id>/delete/', views.delete_employee, name='delete_employee'),

    # Trips
    path('api/trips/', views.view_trips, name='view_trips'),
    path('trips/create/', views.create_trip, name='create_trip'),
    path('trips/<int:trip_id>/delete/', views.delete_trip, name='delete_trip'),

    # Crew Assignments (composite key)
    path('api/crew-assignments/', views.view_crew_assignments, name='view_crew_assignments'),
    path('crew-assignments/create/', views.create_crew_assignment, name='create_crew_assignment'),
    path('crew-assignments/<int:employee_id>/<int:trip_id>/delete/', views.delete_crew_assignment, name='delete_crew_assignment'),

    # Bookings
    path('api/bookings/', views.view_bookings, name='view_bookings'),
    path('bookings/create/', views.create_booking, name='create_booking'),
    path('bookings/<int:booking_id>/delete/', views.delete_booking, name='delete_booking'),
    
    # Query APIs
    path('api/passenger-bookings/', views.query_passenger_bookings, name='query_passenger_bookings'),
    path('api/station-routes/', views.query_station_routes, name='query_station_routes'),
    path('api/train-trips/', views.query_train_trips, name='query_train_trips'),
    path('api/route-trips/', views.query_route_trips, name='query_route_trips'),
]
