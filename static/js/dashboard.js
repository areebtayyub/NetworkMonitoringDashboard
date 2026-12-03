let hasLoadedDevices = false;

async function fetchDevices()
{
    // Send GET request
    try
    {
        const response = await fetch("/api/devices")

        if(!response.ok)
        {
            throw new Error(`HTTP error! Status: ${response.status}`)
        }

        // Parse JSON response
        const data = await response.json();

        // Return devices
        return data;
    }catch (error)
    {
        console.error("Fetch failed:", error.message);
        return null;
    }
}

function updateSummaryCards(devices)
{
    // Calculate device counts
    const total = devices.length
    let reachable = 0
    let unreachable = 0
    let notChecked = 0
    for (const device of devices)
    {
        if (device.status === "Reachable")
        {
            reachable++
        } else if (device.status === "Unreachable")
        {
            unreachable++
        } else if (device.status === "Not Checked")
        {
            notChecked++
        }
    }
    // Update HTML elements
    document.getElementById("total-devices").textContent = total;
    document.getElementById("reachable-devices").textContent = reachable;
    document.getElementById("unreachable-devices").textContent = unreachable;
    document.getElementById("not-checked-devices").textContent = notChecked;
}

function renderTableMessage(message)
{
    // Retrieve table body
    const tableBody = document.getElementById("device-table-body")
    // Clear existing rows
    tableBody.replaceChildren()
    // Create a row and cell
    const row = document.createElement("tr")
    const cell = document.createElement("td")

    // Set column span to seven
    cell.colSpan = 7
    
    // Assign message text
    cell.textContent = message

    // Append elements
    row.appendChild(cell)
    tableBody.append(row)
}

function renderDeviceTable(devices)
{

    // Retrieve table body
    const tableBody = document.getElementById("device-table-body")
    // Clear existing rows
    tableBody.replaceChildren()

    if (devices.length === 0)
    {
        renderTableMessage("No devices registered. Click Add Device to begin.")
        return 
    }

    // Iterate through devices
    for (const device of devices)
    {

        // Create a table row
        const row = document.createElement("tr")

        // Create table cells
        const deviceNameCell = document.createElement("td")
        const ipAddressCell = document.createElement("td")
        const descriptionCell = document.createElement("td")
        const statusCell = document.createElement("td")
        const latencyCell = document.createElement("td")
        const lastCheckedCell = document.createElement("td")
        const actionsCell = document.createElement("td");

        // Populate cells
        deviceNameCell.textContent = device.device_name
        ipAddressCell.textContent = device.ip_address
        descriptionCell.textContent = device.description ?? "N/A"
        statusCell.textContent = device.status

        if (device.status === "Reachable")
        {
            statusCell.classList.add("status-reachable")
        } else if (device.status === "Unreachable")
        {
            statusCell.classList.add("status-unreachable")
        } else if (device.status === "Not Checked")
        {
            statusCell.classList.add("status-not-checked")
        }

        if (device.latency == null)
        {
            latencyCell.textContent = "N/A"
        } else
        {
            const latency = device.latency.toFixed(2)
            latencyCell.textContent = `${latency} ms`
        }

        if (device.last_checked == null)
        {
            lastCheckedCell.textContent = "N/A"
        } else 
        {
            const lastCheckedDate = new Date(device.last_checked);
            lastCheckedCell.textContent = lastCheckedDate.toLocaleString();
        }

        const monitorButton = document.createElement("button")
        const deleteButton = document.createElement("button")

        monitorButton.type = "button";
        deleteButton.type = "button";
        
        deleteButton.textContent = "Delete"
        monitorButton.textContent = "Monitor"

        monitorButton.classList.add("monitor-btn")
        deleteButton.classList.add("delete-btn")

        monitorButton.dataset.deviceId = device.device_id
        deleteButton.dataset.deviceId = device.device_id

        actionsCell.appendChild(monitorButton)
        actionsCell.appendChild(deleteButton)


        // Append cells to row
        row.appendChild(deviceNameCell)
        row.appendChild(ipAddressCell)
        row.appendChild(descriptionCell)
        row.appendChild(statusCell)
        row.appendChild(latencyCell)
        row.appendChild(lastCheckedCell)
        row.appendChild(actionsCell)

        // Append row to table body
        tableBody.append(row)
    }
}

async function loadDashboard()
{
    // Retrieve devices
    try{
        const devices = await fetchDevices()

        const feedback = document.getElementById("feedback-message");
        feedback.classList.remove("feedback-error");
        feedback.textContent = "";

        // Check whether retrieval failed
        if (devices === null)
        {
            feedback.classList.add("feedback-error");
            feedback.textContent = "Unable to retrieve devices. Please try again."

            if (hasLoadedDevices === false)
            {
                renderTableMessage("Unable to retrieve devices.");
            }
            return null
        }

        hasLoadedDevices = true

        // Update summary cards
        updateSummaryCards(devices)
        renderDeviceTable(devices)
    } catch (error) 
    {
        console.error("Fetch failed:", error.message);
        return null;
    }
}

loadDashboard()