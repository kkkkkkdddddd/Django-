from django.db import models


class Station(models.Model):
    station_id = models.AutoField(primary_key=True)
    station_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'Station'

    def __str__(self):
        return self.station_name


class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    route_name = models.CharField(max_length=100)
    base_distance = models.IntegerField()
    journey_time = models.TimeField()
    start_station = models.ForeignKey(
        'Station',
        models.DO_NOTHING,
        db_column='start_station_id',
        related_name='routes_departing',
    )
    terminal_station = models.ForeignKey(
        'Station',
        models.DO_NOTHING,
        db_column='terminal_station_id',
        related_name='routes_arriving',
    )
    operational_status = models.CharField(
        max_length=11,
        db_column='operational_status',
        choices=[
            ('active', 'active'),
            ('planned', 'planned'),
            ('maintenance', 'maintenance'),
        ],
    )

    class Meta:
        managed = False
        db_table = 'Route'

    def __str__(self):
        return self.route_name


class Train(models.Model):
    train_id = models.AutoField(primary_key=True)
    train_model = models.CharField(max_length=100)
    model_year = models.IntegerField()
    capacity = models.IntegerField()
    status = models.CharField(
        max_length=12,
        choices=[
            ('service', 'service'),
            ('maintenance', 'maintenance'),
            ('repair', 'repair'),
        ],
    )

    class Meta:
        managed = False
        db_table = 'Train'

    def __str__(self):
        return f"{self.train_model} ({self.train_id})"


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    hire_date = models.DateField()
    role_type = models.CharField(max_length=20, db_column='role_type')

    class Meta:
        managed = False
        db_table = 'Employee'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Trip(models.Model):
    trip_id = models.AutoField(primary_key=True)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    price_direct = models.DecimalField(max_digits=10, decimal_places=2)
    price_connecting = models.DecimalField(max_digits=10, decimal_places=2)
    route = models.ForeignKey('Route', models.DO_NOTHING)
    train = models.ForeignKey('Train', models.DO_NOTHING)
    connecting_trip = models.ForeignKey('self', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Trip'

    def __str__(self):
        return f"Trip {self.trip_id}"


class CrewAssignment(models.Model):
    pk = models.CompositePrimaryKey('employee_id', 'trip_id')
    employee = models.ForeignKey('Employee', models.DO_NOTHING, db_column='employee_id')
    trip = models.ForeignKey('Trip', models.DO_NOTHING, db_column='trip_id')
    assigned_role = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'Crew_Assignment'

    def __str__(self):
        return f"Emp {self.employee_id} on Trip {self.trip_id}"


class Passenger(models.Model):
    passenger_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField()
    passenger_type = models.CharField(max_length=7)

    class Meta:
        managed = False
        db_table = 'Passenger'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    booking_date = models.DateTimeField()
    travel_class = models.CharField(max_length=16)
    seat_number = models.CharField(max_length=10)
    passenger = models.ForeignKey(Passenger, models.DO_NOTHING, db_column='passenger_id')
    trip = models.ForeignKey(Trip, models.DO_NOTHING, db_column='trip_id')

    class Meta:
        managed = False
        db_table = 'Booking'
        unique_together = (('trip', 'seat_number'),)

    def __str__(self):
        return f"Booking {self.booking_id}"
