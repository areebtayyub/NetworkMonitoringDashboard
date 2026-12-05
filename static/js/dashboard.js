let hasLoadedDevices = false
let isBusy = false
const MONITORING_INTERVAL = 60000


function setButtonsDisabled(disabled)
{
    const allButtons = document.querySelectorAll("button")
    
    for (const button of allButtons)
    {
        button.disabled = disabled 
    }
}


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

async function deleteDevice(deviceId, deviceName, ipAddress)
{
    if (isBusy)
    {
        return 
    }

    if (!window.confirm(`Are you sure you want to delete ${deviceName} (${ipAddress})?`))
    {
        return
    }

    isBusy = true 
    setButtonsDisabled(true)
    try
    {
        // Send DELETE request
        const options = 
        {
            method: 'DELETE',
        }

        const response = await fetch(`/api/devices/${deviceId}`,options)
        // Parse response JSON
        const result = await response.json()

        // Check whether deletion was successful
        if (response.status === 200)
        {
            const dashboardUpdated = await loadDashboard()
            if (dashboardUpdated)
            {
                showFeedback(`${deviceName} was deleted successfully!`, "success")
            } else
            {
                showFeedback(`${deviceName} was deleted, but the dashboard could not be refreshed.`,
                    "error")
            }
            
        } else
        {
            showFeedback(result.error ?? "Unable to delete device.", "error")
        }
    }
    catch (error)
    {

        showFeedback("Unable to complete the request. Please try again.", "error")
        console.error("Error: ", error)
    }
    finally
    {
        isBusy = false
        setButtonsDisabled(false)
    }
}

async function monitorAllDevices()
{

    if (isBusy)
    {
        return 
    }

    isBusy = true 
    setButtonsDisabled(true)
    try
    {
        const options =
        {
            method: 'POST',
        }

        showFeedback(`Please wait, all devices are being checked...`, "info")
        const response = await fetch("/api/monitor", options)
        const result = await response.json()

        console.log(response.status)
        console.log(result)

        if (response.status === 200)
        {
            const { total, successful, failed } = result
            const dashboardUpdated = await loadDashboard()
            if (dashboardUpdated)
            {
                if (total === 0)
                {
                    showFeedback(`No devices registered to monitor.`, "info")
                } else if (failed === 0)
                {
                    showFeedback(`All ${total} devices were monitored successfully!`, "success")
                } else if (failed === total)
                {
                    showFeedback(`Monitoring failed for all ${failed} devices.`, "error")
                } else 
                {
                    showFeedback(`Monitoring completed: ${successful} successful, ${failed} failed.`, "error")
                }
            } else
            {
                showFeedback(
                `Monitoring completed: ${successful} successful, ${failed} failed, but the dashboard could not be refreshed.`,
                "error"
                )
            }
        } else 
        {
            showFeedback(result.error ?? "Unable to monitor all devices", "error")
        }

    }
    catch (error)
    {
        showFeedback("Unable to complete the request. Please try again.", "error")
        console.error("Error: ", error)
    } 
    finally
    {
        isBusy = false
        setButtonsDisabled(false)
    }
}

async function monitorDevice(deviceId, deviceName)
{
    if (isBusy)
    {
        return 
    }

    isBusy = true 
    setButtonsDisabled(true)
    try
    {

        const options = 
        {
            method: 'POST',
        }

        showFeedback(`Please wait, ${deviceName} is being checked...`, "info")
        const response = await fetch(`/api/devices/${deviceId}/monitor`, options)
        const result = await response.json()

        if (response.status === 200)
        {
            const dashboardUpdated = await loadDashboard()
            if (dashboardUpdated)
            {
                showFeedback(`${deviceName} was monitored successfully!`, "success")
            } else
            {
                showFeedback(`${deviceName} was monitored, but the dashboard could not be refreshed`, 
                    "error")
            }
        } else 
        {
            showFeedback(result.error ?? "Unable to monitor device", "error")
        }

    }
    catch (error)
    {
        showFeedback("Unable to complete the request. Please try again.", "error")
        console.error("Error: ", error)
    }
    finally
    {
        isBusy = false
        setButtonsDisabled(false)
    }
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

        monitorButton.disabled = isBusy
        deleteButton.disabled = isBusy

        monitorButton.type = "button";
        deleteButton.type = "button";
        
        deleteButton.textContent = "Delete"
        monitorButton.textContent = "Monitor"

        monitorButton.classList.add("monitor-btn")
        deleteButton.classList.add("delete-btn")

        monitorButton.dataset.deviceId = device.device_id
        deleteButton.dataset.deviceId = device.device_id

        monitorButton.addEventListener("click", () => {
            monitorDevice(device.device_id, device.device_name)
        })

        deleteButton.addEventListener("click", () => {
            // Call another function with arguments
            deleteDevice(device.device_id, device.device_name, device.ip_address)
        })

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

function toggleAddDeviceForm()
{
    const form = document.getElementById("add-device-form")
    form.hidden = !form.hidden;
}

function cancelAddDeviceForm()
{
    // Retrieve form
    const form = document.getElementById("add-device-form")
    // Reset form fields
    form.reset()
    // Hide form
    form.hidden = true
}

function showFeedback(message, type)
{
    const feedback = document.getElementById("feedback-message");
    feedback.classList.remove(
    "feedback-success",
    "feedback-error",
    "feedback-info"
    )
    feedback.textContent = "";

    feedback.classList.add(`feedback-${type}`)
    feedback.textContent= message
}

async function submitDevice(event)
{
    // Prevent default form submission
    event.preventDefault()

    if (isBusy)
    {
        return 
    }

    isBusy = true 
    setButtonsDisabled(true)
    try
    {
        // Retrieve input values
        const deviceName = document.getElementById("device-name").value.trim()
        const ipAddress = document.getElementById("ip-address").value.trim()
        const description = document.getElementById("description").value.trim()

        // Construct device object
        const device = 
        {
            device_name : deviceName,
            ip_address : ipAddress,
            description : description
        }
    
    
    
        // Send POST request
        const options = 
        {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(device) // Must stringify JS objects for JSON
        }

        const response = await fetch("/api/devices",options)
        // Parse response JSON
        const result = await response.json()
        // Log HTTP status
        if (response.status === 201)
        {
            cancelAddDeviceForm()
            const dashboardUpdated = await loadDashboard()
            if (dashboardUpdated)
            {
                showFeedback(`${deviceName} was added successfully!`, "success")
            } else
            {
                showFeedback(`${deviceName} was added, but the dashboard could not be refreshed.`,
                    "error")
            }
            
        } else
        {
            showFeedback(result.error ?? "Unable to add device.", "error")
        }
        console.log(response.status)
        // Log response data
        console.log(result)
    
    }
    catch (error)
    {
        // Log error
        showFeedback("Unable to complete the request. Please try again.", "error")
        console.error("Error: ", error)
    }
    finally
    {
        isBusy = false
        setButtonsDisabled(false)
    }
}

function scheduleAutomaticMonitoring()
{
    setTimeout(async () => 
    {
        if (!isBusy && addDeviceForm.hidden)
        {
            await monitorAllDevices()
        }

        scheduleAutomaticMonitoring()
    }, MONITORING_INTERVAL)
    
}

async function initializeDashboard()
{
    await loadDashboard()
    scheduleAutomaticMonitoring()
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
            showFeedback("Unable to retrieve devices. Please try again.", "error")

            if (hasLoadedDevices === false)
            {
                renderTableMessage("Unable to retrieve devices.");
            }
            return false
        }

        hasLoadedDevices = true

        // Update summary cards
        updateSummaryCards(devices)
        renderDeviceTable(devices)
        return true
    } catch (error) 
    {

        console.error("Dashboard update failed:", error.message)
        showFeedback("Unable to update the dashboard. Please try again.", "error")
        return false

    }
}

const addDeviceButton = document.getElementById("add-device-btn")
const cancelDeviceButton = document.getElementById("cancel-btn")
const refreshStatusButton = document.getElementById("refresh-status-btn")
const addDeviceForm = document.getElementById("add-device-form")


addDeviceButton.addEventListener("click", toggleAddDeviceForm)
cancelDeviceButton.addEventListener("click", cancelAddDeviceForm)
refreshStatusButton.addEventListener("click", monitorAllDevices)
addDeviceForm.addEventListener("submit", submitDevice)

initializeDashboard()