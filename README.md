# Network Monitoring Dashboard

## Project Overview

The Network monitoring Dashboard is a locally hosted web application designed to monitor the reachability and latency of network devices through a centralized dashboard.

The program was built using Python, Flask, SQLite, HTML, CSS, and JavaScript. The application allows you to register new devices, monitor their reachability and view their latest response times. Also, it provides a REST API that allows users to interact with the application using tools like Postman.

The project was developed to provide network monitoring solutions for home networks and small testing environments while demonstrating practical skills in backend development, networking, database management, frontend development, and software testing.

## Project Objectives

- Allow users to register, retrieve and remove network devices.
- Provide a dashboard displaying the number of reachable, unreachable and unchecked devices
- Measure and display network latency in milliseconds (ms) to help users assess device responsiveness.
- Support device management through both a web interface and a REST API.
- Provides automatic monitoring at 60-seconds intervals between monitoring cycles while the dashboard is open.
- Maintain persistent device information and the latest monitoring results using a local SQLite database.

## Dashboard Preview

The dashboard provides a centralized interface for monitoring
registered network devices, viewing reachability statuses,
latency measurements and last checked timestamps.

![Network Monitoring Dashboard](screenshots/Dashboard.png)

## Features

- **Device management:** The ability to see all of your devices in one place and being able to add or delete them to your local SQLite database.
- **Network monitoring:** The ability to monitor your devices by using icmplib ping feature to tell users in milliseconds (ms) the average round-trip response time of the ICMP ping request. Also, allowing to monitor all at once or monitoring individually as well.
- **Dashboard Table:** The table is used for displaying all of users network devices in their database and showing the device name, IP address, description, latency, status and date and time of last check.
- **Data validation:** It is used to make sure that the device name and ip addresses are not empty. Also, for ip address it checks for a valid ip and makes sure that only IPV4 addresses are being used.
- **Data persistence:** Since your registered devices and latest monitoring result is stored on a database even after stopping the program or closing the browser all of the user's information will always show since when the browser is reopened or program is started again.
- **Error handling:** This displays to the users what went wrong if a feature didn't work both on the browser and rest API. Like if the monitor button failed due to icmplib failing telling the user to try again or if device name is empty telling user device name is required.
- **Thread locking:** The frontend disables action buttons during monitoring, while the backend uses a shared threading lock to prevent overlapping monitoring operations. Additional monitoring requests are immediately rejected with an HTTP 409 response rather than being queued.
- **Automatic Monitoring:** Automatically checks registered devices after 60-seconds waiting period while the dashboard is open.
- **Device Status Summary:** Display the total number of registered devices and if they were reachable, unreachable or if they haven't been checked yet.
- **Duplicate Device Prevention:** Prevents users from making two devices with the same IP address by using the database's unique constraint.
- **Responsive User Interface:** Automatically adjusting the dashboard layout depending on the user's screen size.
- **REST API Integration:** Allows users to manage and monitor devices directly through HTTP requests without using the dashboard interface.

## Technology Stack

### Backend

- **Python:** Programming language used for all backend development
- **Flask:** Web framework used for REST API, HTTP requests and responses

### Frontend

- **HTML:** Used to create and structure content for the frontend
- **CSS:** Used to style the frontend of the application
- **JavaScript:** Used for all scripting for the frontend

### Database

- **SQLite:** Used to store all of the devices information and latest monitoring results

### Networking

- **icmplib:** Used for all ICMP ping requests for our latency and status updates

### API and Data Exchange

- **REST API:** Used to communicate with frontend and backend through HTTP requests and responses
- **JSON:** Used to send information between the backend and frontend.

### Testing and Code Quality

- **pytest:** Used for automated testing of backend of program
- **pytest-cov:** Used to tell how much of your code is executed with tests
- **Ruff:** Used to help check and format code to meet coding standards

### Development Tools

- **Visual Studio Code (VS Code):** Writing, editing and debugging code.
- **PowerShell:** Executing commands, managing the virtual environment and running the application
- **Git:** Used for version control and to track code changes throughout development
- **GitHub:** Hosting the project repository remotely
- **Postman:** Used to manually test API endpoints and verify HTTP status codes and JSON responses
- **SQLite Viewer:** VS Code extension used to view database tables and stored records
- **pip:** Installing and maintaining Python dependencies
- **venv:** Used to Create an isolated Python development environment

## Installation

### Prerequisites

- **Python:** Tested with Python 3.14.5
- **Operating system:** Tested on Windows 10
- **Git:** Required to clone the repository
- **PowerShell:** Used to execute the installation commands
- **Postman:** Optional tool for interacting with the REST API

### Clone the Repository

Run the following commands:

```powershell
git clone https://github.com/areebtayyub/NetworkMonitoringDashboard.git
cd NetworkMonitoringDashboard
```

### Create a Virtual Environment

Run the below commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

Run the below command if you want to run the application:

```powershell
python -m pip install -r requirements.txt
```

Run the below command if you want to develop further on the application, run test and run the application as well:

```powershell
python -m pip install -r requirements-dev.txt
```

### Run the Application

Run the application with `python app.py`

The program automatically creates a database if one does not exist. If a database already exists, the existing device information and monitoring results are preserved.

### Access the Dashboard

In any browser go to `http://127.0.0.1:5000`

Keep the terminal used to run the application running as the application will not run if closed.
To stop the program use CTRL + C to stop in that terminal

## Application Usage

### Adding a Device

1. Click the Add Device button and a form will appear on your screen.
2. You must add a device name and ip address. The description is optional.
**Note:** When adding an IP it must be IPV4 and must be in the correct format. For example: **192.168.10.1**
3. Once you have put in the information click Save Device button
**Note:** You should get either a successful message and form closes or an error saying what is missing or what went wrong. Another thing to note is that two devices cannot have the same IP the system will tell you if there are any duplicate IP when adding. Lastly, make sure you are authorized to monitor a device before adding it.

**Add Device Form**

![Add Device Form](screenshots/AddDevice_Form.png)

**Successful Device Addition**

![Successful Device Addition](screenshots/AddDevice_Success.png)

**Invalid IPv4 Address**

![Invalid IPv4 Address](screenshots/AddDevice_Error.png)

### Monitoring an Individual Device

1. Click the Monitor button of the same row of that device in the table and monitoring will start.
**Note:** Once the Monitor button is clicked you will be unable to click any other buttons until monitoring is finished.

### Monitoring All Devices

1. Click the Refresh Status button to monitor all devices.
**Note:** Once the Refresh Status button is clicked you will be unable to click any other buttons until monitoring is finished.

### Automatic Monitoring

Automatic monitoring is scheduled using a 60-second timer. The next timer starts after the previous monitoring cycle completes or is skipped. Automatic monitoring requires the dashboard to remain open and is skipped when another operation is in progress or the Add Device form is open. Browser scheduling may also affect the timing.

**Successful Bulk Monitoring**

![Successful Bulk Monitoring](screenshots/Monitoring_Success.png)

### Deleting a Device

1. Click the Delete button of the same row of that device in the table.
2. A pop up will appear and you click OK if you want to delete or Cancel if you do not want to delete

**Successful Device Deletion**

![Successful Device Deletion](screenshots/DeleteDevice_Success.png)

### Understanding Device Status

Below is what all the status mean:

Reachable - Means the device responded to at least one ICMP ping request. You should also have a latency number which is the average round trip in milliseconds (ms).
Unreachable - Means no ICMP ping responses were received during the monitoring attempt. Your latency will show as N/A since there is no latency. This doesn't necessarily mean that the device is offline, it could be the device has a firewall or a network restriction causing no ICMP response.
Not Checked - That means no successful monitoring result has been recorded. To make that device Reachable or Unreachable you can either click the Monitor button in the same row as the table showing or Refresh Status for all devices.

## Testing and Code Quality

### Automated Testing

My automated testing approach was trying to test all elements of the back end and making sure that the correct HTTP requests and correct messages were being received. I was using pytest and the number of tests done in total there are 95 and all of them were successful. I would test all the API elements by making sure that correct HTTP status code was being returned and either a successful or error message was being sent. For example I have a test that uses 999.999.999 for the IP as this ip is invalid so for my test I made sure a HTTP response status code is 400 and the correct error is showing for invalid IP as well. I would test the Create, Read, Update and Delete (CRUD) to make sure all parts are working successfully or showing an error if something went wrong. In my test as well I would use a temporary database as to not alter any of my original database and I did this as well if anyone else wanted to run the tests they were able to without worrying for their own personal database. Also, for my test I would mock network operations as I wanted to check if all parts were successful or not and that it was showing correct data as this would be more difficult to do with the actual network operations.

### Running Tests

Before running the tests make sure you have downloaded below which was mentioned above as well:

```powershell
python -m pip install -r requirements-dev.txt
```

To run all tests you can run below:

```powershell
python -m pytest
```

To see the code coverage with branches run below:

```powershell
python -m pytest --cov=app --cov=database --cov=db_crud --cov=monitoring --cov=network_operations --cov=validation --cov-branch --cov-report=term-missing
```

To see the code coverage with branches inside of an HTML file run two below commands:

```powershell
python -m pytest --cov=app --cov=database --cov=db_crud --cov=monitoring --cov=network_operations --cov=validation --cov-branch --cov-report=html
start htmlcov/index.html
```
The above line should automatically open in your browser with a detailed outline of everything that was tested and what percentage as well.

### Code Coverage
| Coverage Metric | Result |
|---|---:|
| Statement Coverage | 91% |
| Branch Coverage | 94% |
| Combined Coverage | 92% |
| Automated Tests Passed | 95/95 |

Statement coverage measures the percentage of executable Python statements exercised by automated tests. Branch coverage measures the percentage of possible execution branches exercised, such as different outcomes of conditional statements. Combined coverage accounts for both statements and branches.

The project achieved 91% statement coverage, 94% branch coverage and 92% combined coverage across the Python backend, with all 95 automated tests passing. Although these results demonstrate extensive testing, high code coverage does not guarantee that the application is free of defects.

### Code Quality

Used for checking code:
```powershell
ruff check .
```

Used for check formatting without changing files

```powershell
ruff format --check .
```

Used to automatically format Python files:

```powershell
ruff format .
```

ruff check . results: All checks passed
ruff format --check . results: All 14 files formatted


### Manual Testing

The manual testing I did was for my frontend as the backend was mostly taken care of with my automation testing. I had made sure that the dashboard had looked how I wanted it to look. I would check all of the Add Device from the front end making sure that all validation, errors and success messages were being shown to the user properly. Also, making sure both the Monitor buttons and Refresh Status button were locking all other buttons from the users being able to click anything. Another, would be making sure when a user clicks delete the correct info is showing in the popup and making sure OK is deleting that device and Cancel is keeping that device without deleting. Lastly, before any of my automation testing I had run manual backend and API tests as well. This is just a brief run down of what I had done for the manual test.

## Limitations and Future Enhancements

### Current Limitations

- **Browser-dependant automatic monitoring:** Only able to automatically monitor devices when the browser is open.
- **ICMP-based monitoring:** A device might be reachable but a Firewall and network restrictions could prevent it from monitoring those devices.
- **No historical monitoring data:** Only the latest monitoring result is stored for each device.
- **Sequential monitoring:** The total monitoring duration increases as more devices are registered, and the dashboard's action buttons remain disabled until monitoring finishes
- **Limited automated frontend testing:** The automation testing covers most of the Python backend but there is none for the frontend only manual testing
- **Operating system verification:** The system so far has only been tested on Windows 10


### Future Enhancements

- **Pause and resume automatic monitoring:** Able to pause or resume the automatic monitoring
- **Historical latency tracking:** Able to store the last 30 - 40 monitoring results per device
- **Latency graph:** Showing above future enhancement in a graph
- **Batch monitoring:** Monitoring a group of device like 10 devices every 60 seconds instead of all devices at once
- **Backend automatic monitoring:** Having the automatic monitoring when you start the backend instead of needing browser open

## System Architecture

### Component Responsibilities

| Component | Architectural Layer | Responsibility |
|---|---|---|
| `index.html` | Presentation | Used to format and display frontend information  |
| `styles.css` | Presentation | Used to style all the frontend |
| `dashboard.js` | Presentation | Used for scripting on the frontend like sending HTTP request for REST API, scheduling automatic monitoring, dynamically updating the dashboard and handling user interactions|
| `app.py` | API | Used for API requests with validation, error handling and monitor locking |
| `validation.py` | Business Logic | Used to validate IP sent is an IPV4 address |
| `monitoring.py` | Business Logic | Used to monitor a single device or all devices with error handling. It also coordinates all monitoring information by calling network functions and updating databases as well with the results and timestamp. |
| `network_operations.py` | Business Logic | Used for determining device reachability and returning the average round-trip latency if available using ICMP ping request from icmplib  |
| `db_crud.py` | Data Access | Used to Create, Read, Update and Delete for the database. Also, used for parameterized SQL queries and handles database errors  |
| `database.py` | Data Access | Used to create a new database with table if it doesn't exist and to establish database connection |
| `network_monitor.db` | Database | Storing all information for devices  |
| Network Devices | External Systems | The application sends ICMP request to the network devices |

### Architecture Diagram

```mermaid
flowchart TD
    subgraph Presentation Layer
        A[index.html]
        B[styles.css]
        C[dashboard.js]
    end

    subgraph API
        D[app.py]
    end
    subgraph Business Logic
        E[validation.py]
        H[network_operations.py]
        I[monitoring.py]
    end

    subgraph Data Access
        F[db_crud.py]
        G[database.py]
    end

    C <--> |Http Requests and Responses| D
    H --> |Validate IP| E
    D --> |Initialize Database| G
    D --> |	Initiate Device Monitoring| I
    D --> |Database Operations| F
    I --> | Perform Network Check |H
    I --> |Retrieve Devices and Update Monitoring Results|F
    D --> |Validate IP|E
    F --> |Establish Database Connection|G
    subgraph Database
        K[(network_monitor.db)]
    end

    subgraph External Systems
        J[Network Devices]
    end

    H <--> | ICMP Echo Requests and Replies| J
    G --> | SQLite Connection | K

    ...
```

### Application Data Flow

#### Adding a Device

1. The user clicks Add Device and enters the device name, IPv4 address and an optional description.
2. The user submits the form, and `dashboard.js` performs frontend validation. If validation fails, an error message is displayed.
3. Once validation passes, `dashboard.js` disables the action buttons and sends an HTTP POST request to `app.py`.
4. `app.py` validates the submitted information and uses `validation.py` to verify the IPv4 address.
5. If validation passes, `db_crud.py` inserts the device into the database using a connection established through `database.py`.
6. `db_crud.py` returns the operation result, indicating whether the device was created, a duplicate IP address was detected or a database error occurred.
7. `app.py` returns the appropriate HTTP status code and response message to `dashboard.js`.
8. `dashboard.js` displays the appropriate feedback message, refreshes the dashboard following a successful addition and re-enables the action buttons.

#### Monitoring a Device

1. The user clicks the Monitor button for a specific device.
2. `dashboard.js` disables the action buttons and sends an HTTP POST request to `app.py`.
3. `app.py` attempts to acquire the monitoring lock. If another monitoring operation is already in progress, an HTTP 409 response is returned.
4. Once the lock is acquired, `monitoring.py` retrieves the device information through `db_crud.py`.
5. `monitoring.py` calls `network_operations.py`, which validates the IPv4 address and performs ICMP ping requests using `icmplib`.
6. If the network check completes successfully, the device's reachability status, average round-trip latency (if available) and last checked timestamp are updated through `db_crud.py`.
7. `app.py` returns the appropriate HTTP response and releases the monitoring lock regardless of whether the operation succeeds or fails.
8. `dashboard.js` displays the appropriate feedback message, refreshes the dashboard following successful monitoring and re-enables the action buttons.

#### Automatic Monitoring

1. After the dashboard loads, `dashboard.js` schedules an automatic monitoring cycle using a 60-seconds timer.
2. When the timer expires, `dashboard.js` checks whether another operation is in progress or the Add Device form is open. If either condition is true, the monitoring cycle is skipped.
3. If automatic monitoring can proceed, `dashboard.js` disables the action buttons and sends an HTTP POST request to `app.py` to monitor all registered devices.
4. `app.py` attempts to acquire the monitoring lock to prevent overlapping monitoring operations.
5. `monitoring.py` retrieves all registered devices and monitors each device sequentially through `network_operations.py`.
6. Each completed monitoring result is saved to the database through `db_crud.py`. Both reachable and unreachable results are recorded when monitoring completes successfully.
7. `app.py` returns a summary containing the total number of devices, successful monitoring operations and failed monitoring operations. The monitoring lock is released.
8. `dashboard.js` processes the response, displays the appropriate feedback, refreshes the dashboard when monitoring results are returned and re-enables the action buttons.
9. The next 60-seconds timer is scheduled after the current monitoring cycle completes or is skipped.

Automatic monitoring requires the dashboard to remain open in the browser.

#### Deleting a Device

1. The user clicks the Delete button for a specific device.
2. A confirmation dialog displays the device information. If the user cancels, no further action is taken.
3. If the user confirms, `dashboard.js` disables the action buttons and sends an HTTP DELETE request to `app.py`.
4. `app.py` calls `db_crud.py` to delete the selected device using a database connection established through `database.py`.
5. `db_crud.py` returns the operation result, indicating whether the device was deleted, was not found or a database error occurred.
6. `app.py` returns the appropriate HTTP status code and response message to `dashboard.js`.
7. `dashboard.js` displays the appropriate feedback message, refreshes the dashboard following a successful deletion and re-enables the action buttons.


## REST API Documentation

### Base URL

`http://127.0.0.1:5000`

### API Endpoints

| HTTP Method | Endpoint | Description |
| ---|---|---|
| GET | `/api/devices` | Retrieve all devices |
| GET | `/api/devices/<int:device_id>` |  Retrieve a specific device |
| POST | `/api/devices` | Add a new device  |
| DELETE | `/api/devices/<int:device_id>` | Delete a specific device |
| POST | `/api/devices/<int:device_id>/monitor` | 	Monitor a specific device |
| POST | `/api/monitor` | Monitor all devices |

The `device_id` parameter must be an integer representing the device's unique identifier in the database.

### HTTP Status Codes

| Status Code | Meaning | When used in Application |
| ---|---|---|
| 200 | OK | <ul><li>When a single device and all devices retrieved successfully.</li> <li>When a single device is monitored successfully.</li> <li>When bulk monitoring completes and returns a summary of results.</li<li>When a device is deleted successfully.</li></ul> |
| 201 | Created | When a device is added successfully. |
| 400 | Bad Request | When invalid data is provided while adding a device.|
| 404 | Not Found | When a device id cannot be found for getting, deleting or monitoring a device. |
| 409 | Conflict | <ul><li>Used for when monitoring is already in progress</li> <li>Used for when the same IP address already existing when adding a device</li><ul> |
| 500 | Internal Server Error | <ul><li>Used for database failures</li><li>Used for monitoring failure</li></ul> |

### Request and Response Examples

All API requests and responses use JSON where applicable. Requests
containing a JSON body must include the `Content-Type: application/json`
header.

The following examples use sample device information for demonstration.

#### Retrieve All Devices

**Endpoint** `GET /api/devices`

**Request Body**: Not required

**Successful Response:**

```json
    [
        {
            "device_id": 1,
            "device_name": "Computer",
            "ip_address": "127.0.0.1",
            "description": "Personal Computer",
            "status": "Reachable",
            "latency": 0.23,
            "last_checked": "2026-12-10T17:00:00+00:00"
        }
    ]
```

If no devices are registered, an empty JSON array is returned

**Possible Errors:**

- 500 — Unable to retrieve devices.

#### Retrieve a Specific Device

**Endpoint:** `GET /api/devices/1`

**Request Body:** Not required.

**Successful Response (200):**

```json
{
    "device_id": 1,
    "device_name": "Computer",
    "ip_address": "127.0.0.1",
    "description": "Personal Computer",
    "status": "Reachable",
    "latency": 0.23,
    "last_checked": "2026-12-10T17:00:00+00:00"
}
```
**Possible Errors:**

- 404 — Device not found.
- 500 — Unable to retrieve the device.

#### Add a Device

**Endpoint:** `POST /api/devices`

**Request Body:**

```json
{
    "device_name": "Computer",
    "ip_address": "127.0.0.1",
    "description": "Personal Computer"
}
```

The device name and IPv4 address is required. The description is optional

**Successful Response (201):**

```json
{
    "message" : "Device was added successfully!"
}
```

**Possible Errors:**

- 400 — Invalid or missing device information.
- 409 — A device with this IP address already exists.
- 500 — Unable to add device.

**Example Error Response (409):**

```json
{
    "error": "A device with this IP address already exists"
}
```

#### Delete a Device

**Endpoint:** `DELETE /api/devices/1`

**Request Body:** Not required.

**Successful Response (200):**

```json
{
    "message": "Device was deleted successfully"
}
```

**Possible Errors:**

- 404 — Device not found.
- 500 — Unable to delete device.

#### Monitor a Specific Device

**Endpoint:** `POST /api/devices/1/monitor`

**Request Body:** Not required.

**Successful Response (200):**

```json
{
    "message": "Device monitoring completed successfully"
}
```

The device's reachability status, latency and last checked time stamp are updated in the database. The updated information can be retrieved by using `GET /api/devices/1`

**Possible Errors:**

- 404 - Device not found
- 409 - Monitoring in progress
- 500 - Unable to monitor device

#### Monitor All Devices

**Endpoint:** `POST /api/monitor`

**Request Body:** Not required.

**Successful Response (200):**

```json
{
    "total" : 3,
    "successful" : 3,
    "failed" : 0
}
```

**Example Response with Partial Monitoring Failures (200):**

```json
{
    "total" : 3,
    "successful" : 2,
    "failed" : 1
}
```

Updated device information can be retrieved using `GET /api/devices`.

**Possible Errors:**

- 409 - Monitoring in progress
- 500 - Unable to monitor devices


**Example Error Response (409):**

```json
{
    "error": "Monitoring is already in progress"
}
```

### API Behavior and Error Handling

#### Input Validation

The API validates incoming device information before performing database operations. The device name and IPV4 address must be strings that are not empty, while the description is optional.

Leading and trailing whitespaces are removed and IPV4 addresses are validated using Python's built-in `ipaddress` module. Invalid input is rejected with an HTTP 400 response.

#### Duplicate Prevention

The database uses a UNIQUE constraint on the IP address column to prevent multiple devices from being registered to the same IP address.

When a duplicate IP is detected, the API returns an HTTP 409 response with an appropriate error message.

#### Concurrency Protection

The application uses Python's threading lock to prevent overlapping monitoring operations within the same backend process.

Both individual and bulk monitoring share the same lock. If a monitoring request is already in progress, multiple monitoring requests are rejected with an HTTP 409 response rather than being queued.

The lock is released in a finally block to ensure that the lock is released even if the monitoring operations fail.

#### Monitoring Results

A successful monitoring operation does not necessarily mean that a device is reachable.

A device can be Unreachable while the monitoring operation is successful, provided that the network check is successful and saves it to the database.

When no latency measurement is available, the latency is stored as NULL in the database and returned null in JSON response where the `dashboard.js` is told to display NULL as N/A.

#### Partial Monitoring Failure

During bulk monitoring, devices are monitored sequentially. If an individual monitoring operation fails, the application continues monitoring the remaining devices.

The API returns an HTTP 200 response containing the total number of devices and the number of successful and failed monitoring operations, even if all individual monitoring operations fail.

If the application cannot retrieve the device list to begin bulk monitoring, an HTTP 500 response is returned.

#### Database Error

Database operations include exception handling to manage failures without unnecessarily interrupting the application.

The API returns appropriate HTTP status codes and error messages when database operations fail.

Parameterized SQL queries are used to protect against SQL injection, and database connections are closed after operations are completed.