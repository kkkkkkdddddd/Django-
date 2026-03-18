CREATE DATABASE LLL;
USE LLL;
CREATE TABLE Station (
    station_id INT AUTO_INCREMENT PRIMARY KEY,
    station_name VARCHAR(100) NOT NULL UNIQUE,
    city VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE Route (
    route_id INT AUTO_INCREMENT PRIMARY KEY,
    route_name VARCHAR(255) NOT NULL UNIQUE,
    start_station_id INT NOT NULL,
    terminal_station_id INT NOT NULL,
    base_distance INT NOT NULL COMMENT 'Base Distance of the Route (kilometers)',
    journey_time TIME NOT NULL COMMENT 'Estimated Journey Time',
    operational_status ENUM('active', 'planned', 'maintenance') NOT NULL DEFAULT 'planned',
    CONSTRAINT fk_route_start_station FOREIGN KEY (start_station_id) 
        REFERENCES Station(station_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_route_term_station FOREIGN KEY (terminal_station_id) 
        REFERENCES Station(station_id) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Route_Stops (Route Stops - M:N Association Table)
-- Serves to establish the M:N (Many-to-Many) relationship between Route and Station
CREATE TABLE Route_Stops (
    route_id INT NOT NULL,
    station_id INT NOT NULL,
    stop_sequence INT NOT NULL COMMENT 'Stop Sequence(1, 2, 3...)',
    PRIMARY KEY (route_id, station_id),
    UNIQUE KEY (route_id, stop_sequence), 
    CONSTRAINT fk_rs_route FOREIGN KEY (route_id) REFERENCES Route(route_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT fk_rs_station FOREIGN KEY (station_id) REFERENCES Station(station_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Train 
CREATE TABLE Train (
    train_id INT AUTO_INCREMENT PRIMARY KEY,
    train_model VARCHAR(100) NOT NULL,
    model_year INT NOT NULL,
    capacity INT NOT NULL,
    status ENUM('service', 'maintenance', 'repair') NOT NULL DEFAULT 'service',
    CONSTRAINT chk_model_year CHECK (model_year > 1990)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Employee (Employee Table - Generalization Superclass)
-- Implements the generalization required by Task 6
CREATE TABLE Employee (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    hire_date DATE NOT NULL,
    role_type ENUM('Crew', 'Management', 'Maintenance', 'Sales') NOT NULL COMMENT 'Generalization Discriminator '
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Crew_Member (Crew_Member Table - Generalization Subclass)
CREATE TABLE Crew_Member (
    employee_id INT PRIMARY KEY,
    crew_role ENUM('driver', 'conductor', 'head_conductor', 'service', 'security') NOT NULL,
    certification_id VARCHAR(100) DEFAULT NULL,
    CONSTRAINT fk_crew_employee FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Management_Staff (Management_Staff Table - Generalization Subclass)
CREATE TABLE Management_Staff (
    employee_id INT PRIMARY KEY,
    department VARCHAR(100) NOT NULL,
    office_location VARCHAR(100) NOT NULL,
    CONSTRAINT fk_mgmt_employee FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Maintenance_Staff (Maintenance_Staff Table - Generalization Subclass)
CREATE TABLE Maintenance_Staff (
    employee_id INT PRIMARY KEY,
    specialization VARCHAR(100) NOT NULL,
    safety_rating INT NOT NULL,
    CONSTRAINT fk_maint_employee FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
-- 9. Trip (Trip Table)
-- Contains a price field and a recursive foreign key
CREATE TABLE Trip (
    trip_id INT AUTO_INCREMENT PRIMARY KEY,
    departure_time DATETIME NOT NULL,
    arrival_time DATETIME NOT NULL,
    price_direct DECIMAL(10, 2) NOT NULL COMMENT 'Direct Fare ',
    price_connecting DECIMAL(10, 2) NOT NULL COMMENT 'Transfer Fare ',
    route_id INT NOT NULL,
    train_id INT NOT NULL,
    connecting_trip_id INT NULL COMMENT 'Recursive Foreign Key (for Transfer Connections)',
    CONSTRAINT fk_trip_route FOREIGN KEY (route_id) REFERENCES Route(route_id)
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    CONSTRAINT fk_trip_train FOREIGN KEY (train_id) REFERENCES Train(train_id)
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    CONSTRAINT fk_trip_connect FOREIGN KEY (connecting_trip_id) REFERENCES Trip(trip_id)
        ON DELETE SET NULL 
        ON UPDATE CASCADE,
    CONSTRAINT chk_times CHECK (arrival_time > departure_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 10. Crew_Assignment(Crew_Assignment Table - M:N Linkage)

CREATE TABLE Crew_Assignment (
    employee_id INT NOT NULL,
    trip_id INT NOT NULL,
    assigned_role VARCHAR(100) NOT NULL COMMENT 'Like "driver 1", "head_conductor"',
    PRIMARY KEY (employee_id, trip_id),
    CONSTRAINT fk_ca_emp FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    CONSTRAINT fk_ca_trip FOREIGN KEY (trip_id) REFERENCES Trip(trip_id)
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 11. Passenger (Passenger table)
CREATE TABLE Passenger (
    passenger_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    dob DATE NOT NULL,
    passenger_type ENUM('adult', 'student', 'senior', 'child') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 12. Passenger_Contact (Passenger Contact Information Table - Multi-valued Attribute Table)  
-- Supports storing multiple contact numbers for a single Passenger
CREATE TABLE Passenger_Contact (
    passenger_id INT NOT NULL,
    contact_number VARCHAR(20) NOT NULL,
    PRIMARY KEY (passenger_id, contact_number),
    CONSTRAINT fk_pc_passenger FOREIGN KEY (passenger_id) REFERENCES Passenger(passenger_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 13. Booking (Booking table)
CREATE TABLE Booking (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    booking_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    travel_class ENUM('Standard', 'Standard Premier', 'Business Premier') NOT NULL,
    seat_number VARCHAR(10) NOT NULL,
    passenger_id INT NOT NULL,
    trip_id INT NOT NULL,
    UNIQUE(trip_id, seat_number),
    CONSTRAINT fk_booking_pass FOREIGN KEY (passenger_id) REFERENCES Passenger(passenger_id)
        ON DELETE RESTRICT -- Business Rule: Passengers cannot be deleted if they have existing bookings.
        ON UPDATE CASCADE,
    CONSTRAINT fk_booking_trip FOREIGN KEY (trip_id) REFERENCES Trip(trip_id)
        ON DELETE RESTRICT -- Business Rule: Trips cannot be deleted if they have existing bookings.
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;




-- Task 7: Data Population (SQL INSERT Statements)

-- 1. Populate the Station (Station Table) - 10 Rows
INSERT INTO Station (station_name, city, country) VALUES
('London St Pancras', 'London', 'UK'),
('Paris Nord', 'Paris', 'France'),
('Brussels-Midi', 'Brussels', 'Belgium'),
('Cologne Hbf', 'Cologne', 'Germany'),
('Amsterdam Centraal', 'Amsterdam', 'Netherlands'),
('Rotterdam Centraal', 'Rotterdam', 'Netherlands'),
('Lille Europe', 'Lille', 'France'),
('Ashford International', 'Ashford', 'UK'),
('Ebbsfleet International', 'Ebbsfleet', 'UK'),
('London Stratford', 'London', 'UK'); --  

-- 2. Populate the Route (Route Table) - 10 Rows
INSERT INTO Route (route_name, start_station_id, terminal_station_id, base_distance, journey_time, operational_status) VALUES
('London-Paris', 1, 2, 492, '02:15:00', 'active'),    -- ID 1
('London-Brussels', 1, 3, 373, '01:56:00', 'active'), -- ID 2
('Brussels-Cologne', 3, 4, 230, '01:45:00', 'active'), -- ID 3
('London-Amsterdam', 1, 5, 470, '03:55:00', 'active'), -- ID 4
('London Stratford-Paris', 10, 2, 480, '02:10:00', 'planned'), -- ID 5 
('London Stratford-Cologne', 10, 4, 600, '04:05:00', 'planned'), -- ID 6 
('Paris-London', 2, 1, 492, '02:15:00', 'active'),    -- ID 7
('Brussels-London', 3, 1, 373, '01:56:00', 'active'), -- ID 8
('London-Rotterdam', 1, 6, 400, '03:00:00', 'active'), -- ID 9
('Paris-Amsterdam', 2, 5, 520, '03:15:00', 'maintenance'); -- ID 10

-- 3. Populate the Route_Stops (Route-Stops Association Table - M:N Relationship)
INSERT INTO Route_Stops (route_id, station_id, stop_sequence) VALUES
(1, 1, 1), (1, 7, 2), (1, 2, 3), -- London-Lille-Paris
(2, 1, 1), (2, 9, 2), (2, 3, 3), -- London-Ebbsfleet-Brussels
(3, 3, 1), (3, 4, 2), -- Brussels-Cologne
(4, 1, 1), (4, 6, 2), (4, 5, 3), -- London-Rotterdam-Amsterdam
(5, 10, 1), (5, 7, 2), (5, 2, 3), -- Stratford-Lille-Paris
(10, 2, 1), (10, 7, 2), (10, 5, 3); -- Paris-Lille-Amsterdam

-- 4. Populate the Train (Train Table) - 10 Rows
INSERT INTO Train (train_model, model_year, capacity, status) VALUES
('Eurostar e320', 2018, 900, 'service'),        -- ID 1 (Modern)
('Eurostar e320', 2019, 900, 'service'),        -- ID 2 (Modern)
('Class 373', 2010, 750, 'service'),            -- ID 3 (Old)
('Class 373', 2011, 750, 'maintenance'),      -- ID 4 (Old,Under maintenance)
('Eurostar e320', 2017, 900, 'service'),        -- ID 5 (Modern)
('Class 373', 2012, 750, 'repair'),             -- ID 6 (Old)
('Eurostar e320', 2020, 900, 'service'),        -- ID 7 (Modern)
('Eurostar e320', 2016, 900, 'service'),        -- ID 8 (Modern)
('Class 373', 2014, 750, 'service'),            -- ID 9 (Old)
('Class 373', 2009, 750, 'service');            -- ID 10 (Old)

-- 5. Populate the Employee (Employee Table - Generalization Superclass) - 13 Rows
INSERT INTO Employee (first_name, last_name, hire_date, role_type) VALUES
('Mary', 'Poppins', '2018-05-10', 'Crew'),          -- ID 1 (Mary Poppins)
('John', 'Smith', '2017-02-15', 'Crew'),            -- ID 2 (Driver)
('Peter', 'Jones', '2019-11-20', 'Crew'),          -- ID 3 (Driver)
('Susan', 'White', '2018-08-01', 'Crew'),          -- ID 4 (Head Conductor)
('David', 'Brown', '2020-03-30', 'Crew'),          -- ID 5 (Service)
('Sarah', 'Miller', '2021-01-10', 'Crew'),          -- ID 6 (Service)
('Michael', 'Davis', '2019-06-05', 'Crew'),          -- ID 7 (Service)
('Emily', 'Wilson', '2022-04-12', 'Crew'),          -- ID 8 (Service)
('Chris', 'Taylor', '2018-02-18', 'Crew'),          -- ID 9 (Service)
('James', 'Anderson', '2017-09-03', 'Crew'),       -- ID 10 (Security)
('Laura', 'Thomas', '2019-12-01', 'Crew'),          -- ID 11 (Security)
('Robert', 'King', '2015-01-15', 'Management'),   -- ID 12 (Manager)
('Tom', 'Maintenance', '2022-01-01', 'Maintenance'); -- ID 13 (Maintenance)

-- 6. Populate the Crew_Member (Crew_Member Table - Subclass)
INSERT INTO Crew_Member (employee_id, crew_role, certification_id) VALUES
(1, 'conductor', 'C-1001'), (2, 'driver', 'D-2001'), (3, 'driver', 'D-2002'),
(4, 'head_conductor', 'C-1002'), (5, 'service', 'S-3001'), (6, 'service', 'S-3002'),
(7, 'service', 'S-3003'), (8, 'service', 'S-3004'), (9, 'service', 'S-3005'),
(10, 'security', 'SEC-4001'), (11, 'security', 'SEC-4002');

-- 7. Populate the Management_Staff (Management_Staff Table - Subclass)
INSERT INTO Management_Staff (employee_id, department, office_location) VALUES
(12, 'Operations', 'London HQ');

-- 8. Populate the Maintenance_Staff (Maintenance Staff Table - Subclass)
INSERT INTO Maintenance_Staff (employee_id, specialization, safety_rating) VALUES
(13, 'Electrical Systems', 5);

-- 9. Populate the Trip (Trip Table) - 10 Rows
-- price_direct / price_connecting
INSERT INTO Trip (departure_time, arrival_time, price_direct, price_connecting, route_id, train_id, connecting_trip_id) VALUES
('2025-11-20 09:00:00', '2025-11-20 11:30:00', 120.00, 90.00, 1, 1, NULL), -- ID 1 (L-P, Direct)
('2025-11-20 10:00:00', '2025-11-20 12:00:00', 100.00, 75.00, 2, 3, NULL), -- ID 2 (L-B, Direct, Using outdated train)
('2025-11-20 12:30:00', '2025-11-20 14:30:00', 60.00, 40.00, 3, 5, NULL), -- ID 3 (B-C, Direct)
('2025-11-21 09:00:00', '2025-11-21 11:00:00', 100.00, 75.00, 2, 1, 3),   -- ID 4 (L-B, Transfer, Continuing ID 3)
('2020-12-15 14:00:00', '2020-12-15 16:30:00', 130.00, 95.00, 1, 7, NULL), -- ID 5 
('2020-12-16 10:00:00', '2020-12-16 12:30:00', 130.00, 95.00, 1, 8, NULL), -- ID 6 
('2025-11-22 08:00:00', '2025-11-22 11:00:00', 150.00, 110.00, 4, 1, NULL), -- ID 7
('2025-11-23 11:00:00', '2025-11-23 13:30:00', 120.00, 90.00, 1, 5, NULL), -- ID 8
('2025-11-24 13:00:00', '2025-11-24 15:00:00', 100.00, 75.00, 2, 9, NULL), -- ID 9
('2025-11-25 15:00:00', '2025-11-25 18:00:00', 150.00, 110.00, 4, 7, NULL); -- ID 10

-- 10. Populate the Crew_Assignment (Crew_Assignment Table)
INSERT INTO Crew_Assignment (employee_id, trip_id, assigned_role) VALUES
(1, 1, 'conductor'), (2, 1, 'driver'), (3, 1, 'driver'), (4, 1, 'head_conductor'),
(5, 1, 'service'), (6, 1, 'service'), (7, 1, 'service'), (8, 1, 'service'),
(9, 1, 'service'), (10, 1, 'security'), (11, 1, 'security');
-- Allocate Mary Poppins t ID2
INSERT INTO Crew_Assignment (employee_id, trip_id, assigned_role) VALUES (1, 2, 'head_conductor');
SELECT passenger_id from Passenger;
-- 11. Populate the Passenger (Passenger Table) - 10 Rows
INSERT INTO Passenger (first_name, last_name, dob, passenger_type) VALUES
('John', 'Doe', '2001-05-10', 'student'),     -- ID 1 (Student)
('Jane', 'Smith', '2002-08-20', 'student'),     -- ID 2 (Student)
('Alice', 'Green', '1985-11-02', 'adult'),      -- ID 3
('Bob', 'White', '1950-01-30', 'senior'),       -- ID 4
('Charlie', 'Black', '2010-07-15', 'child'),    -- ID 5
('David', 'King', '1990-03-22', 'adult'),
('Eva', 'Moore', '2000-12-01', 'student'),      -- ID 7 (Student)
('Frank', 'Hill', '1975-06-18', 'adult'),
('Grace', 'Lee', '1960-09-14', 'senior'),
('Henry', 'Walker', '1999-04-05', 'student');   -- ID 10 (Student)

-- 12. Populate the Passenger_Contact (Multi-valued Attribute Table)
INSERT INTO Passenger_Contact (passenger_id, contact_number) VALUES
(1, '07700900111'), (3, '02071234567'),
(2, '07700900222'), (9, '07700900333'),
(7, '07700900777'), (10, '07700901010'),
(4, '02079998888'), (5, '01217776666'),
(6, '07700900666'), (8, '07700900888');  

-- 13. Populate the Booking (Booking Table) - 10 Rows
INSERT INTO Booking (booking_date, travel_class, seat_number, passenger_id, trip_id) VALUES
('2025-11-01 10:30:00', 'Standard', 'A12', 1, 1),
('2025-11-01 11:00:00', 'Business Premier', 'B05', 4, 1),
('2025-11-02 09:00:00', 'Standard Premier', 'C07', 6, 2),
('2025-11-03 14:20:00', 'Standard', 'D14', 9, 4),
('2020-12-01 08:15:00', 'Standard', 'E02', 1, 5), -- Student (John) on L-P, Dec 2020
('2020-12-01 08:16:00', 'Standard', 'E03', 2, 5), -- Student (Jane) on L-P, Dec 2020
('2020-12-02 17:30:00', 'Standard', 'A10', 7, 6), -- Student (Eva) on L-P, Dec 2020
('2020-12-03 10:00:00', 'Standard Premier', 'F01', 3, 5), -- Adult (Alice) on same trip
('2025-11-10 11:00:00', 'Business Premier', 'G03', 4, 7),
('2025-11-11 12:00:00', 'Standard', 'H08', 10, 8);



SELECT
    t.trip_id,
    t.departure_time,
    r.route_name
FROM Trip t
JOIN Crew_Assignment ca ON t.trip_id = ca.trip_id
JOIN Employee e ON ca.employee_id = e.employee_id
JOIN Route r ON t.route_id = r.route_id
WHERE e.first_name = 'Mary' AND e.last_name = 'Poppins';


 
SELECT
    train_id,
    train_model,
    model_year
FROM Train
WHERE status = 'maintenance';
 

 
SELECT
    r.route_name AS PlannedRoute,
    s_start.station_name AS StartStation,
    s_term.station_name AS TerminalStation
FROM Route r
JOIN Station s_start ON r.start_station_id = s_start.station_id
JOIN Station s_term ON r.terminal_station_id = s_term.station_id
WHERE r.operational_status = 'planned';

 

 
SELECT
    t.train_id,
    t.train_model,
    COUNT(tr.trip_id) AS trip_count
FROM Train t
LEFT JOIN Trip tr ON t.train_id = tr.train_id
GROUP BY t.train_id, t.train_model
ORDER BY trip_count ASC;

 
SELECT
    trip_id,
    COUNT(employee_id) AS crew_count
FROM Crew_Assignment
GROUP BY trip_id
HAVING crew_count = 11;


 
 
SELECT
    t1.trip_id AS initial_trip,
    t1.departure_time AS initial_departure,
    t2.trip_id AS connecting_trip,
    t2.departure_time AS connecting_departure,
    t1.price_connecting
FROM Trip t1
JOIN Trip t2 ON t1.connecting_trip_id = t2.trip_id;


 
SELECT
    COUNT(DISTINCT b.passenger_id) AS student_passenger_count
FROM Booking b
JOIN Passenger p ON b.passenger_id = p.passenger_id
WHERE
    p.passenger_type = 'student'
    AND b.trip_id IN (
        SELECT t.trip_id
        FROM Trip t
        JOIN Route r ON t.route_id = r.route_id
        WHERE
            (t.departure_time BETWEEN '2020-12-01 00:00:00' AND '2020-12-31 23:59:59')
            AND r.start_station_id = (SELECT station_id FROM Station WHERE station_name = 'London St Pancras')
            AND r.terminal_station_id = (SELECT station_id FROM Station WHERE station_name = 'Paris Nord')
    );

 

SELECT
    e.employee_id,
    e.first_name,
    e.last_name
FROM Employee e
JOIN Crew_Member cm ON e.employee_id = cm.employee_id
WHERE
    cm.crew_role = 'driver'
    AND e.employee_id NOT IN (
        SELECT ca.employee_id
        FROM Crew_Assignment ca
        JOIN Trip t ON ca.trip_id = t.trip_id
        WHERE t.departure_time BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
    );

SELECT
    AVG(passenger_counts.p_count) AS avg_passengers_per_trip
FROM (
    SELECT
        t.trip_id,
        COUNT(b.booking_id) AS p_count
    FROM Trip t
    JOIN Booking b ON t.trip_id = b.trip_id
    JOIN Route r ON t.route_id = r.route_id
    WHERE r.route_name = 'London-Paris'
    GROUP BY t.trip_id
) AS passenger_counts;
