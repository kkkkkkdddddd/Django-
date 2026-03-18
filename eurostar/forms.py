from django import forms
from .models import Passenger, Station, Route, Train, Employee, Trip, CrewAssignment, Booking


class PassengerForm(forms.ModelForm):
    dob = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), input_formats=['%Y-%m-%d'])

    class Meta:
        model = Passenger
        fields = ['first_name', 'last_name', 'dob', 'passenger_type']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last name'}),
            'passenger_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'adult/student/senior/child'}),
        }


class StationForm(forms.ModelForm):
    class Meta:
        model = Station
        fields = ['station_name', 'city', 'country']


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = [
            'route_name',
            'start_station',
            'terminal_station',
            'base_distance',
            'journey_time',
            'operational_status',
        ]
        widgets = {
            'journey_time': forms.TimeInput(attrs={'type': 'time'}),
        }


class TrainForm(forms.ModelForm):
    class Meta:
        model = Train
        fields = ['train_model', 'model_year', 'capacity', 'status']


class EmployeeForm(forms.ModelForm):
    hire_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), input_formats=['%Y-%m-%d'])

    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'hire_date', 'role_type']


class TripForm(forms.ModelForm):
    departure_time = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}), input_formats=['%Y-%m-%dT%H:%M'])
    arrival_time = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}), input_formats=['%Y-%m-%dT%H:%M'])

    class Meta:
        model = Trip
        fields = ['departure_time', 'arrival_time', 'price_direct', 'price_connecting', 'route', 'train', 'connecting_trip']


class CrewAssignmentForm(forms.ModelForm):
    class Meta:
        model = CrewAssignment
        fields = ['employee', 'trip', 'assigned_role']


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['travel_class', 'seat_number', 'passenger', 'trip']
