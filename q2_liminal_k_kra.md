# Q2 2026 Liminal-K Key Result Areas (KRAs) & Tasks

This document outlines the Key Result Areas (KRAs) and detailed task breakdowns for the **Liminal-K** project in Q2 2026. The focus is entirely on outcomes and deliverables rather than the engineering effort.

---

## 1. Hardware Alarm Indicators & Audio Disconnect Fixes [P0]

* **Owner:** `@Aakash`  
* **Duration:** 4 Days  
* **Outcome-Oriented KRA:** Deliver accurate chain cut/disconnect alerts and visual indicators on Vigil when sensors are directly connected to Liminal Kore.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #404: Direct Connect Chain Cut/Disconnect Icon Fix**  
    *   *Explanation:* When a sensor is directly wired to the Kore controller without routing through a relay panel, the Vigil UI fails to render the chain cut/disconnect indicator icon during outages. This leaves operators unaware of physical link drops. This task requires rewriting the frontend event listener to check direct-connect port statuses and immediately overlay the appropriate disconnect symbol on the sensor map node.
*   **[ ] #403: Audio Alarm on Chain Disconnect**  
    *   *Explanation:* When a sensor loses connection, the system fails to play the designated audio warning. This task requires hooking the disconnect event handler to the Vigil audio playback service, ensuring the specific alarm sound triggers immediately upon signal loss.
*   **[ ] #386: Fix False Chain Cut Alerts**  
    *   *Explanation:* A bug in the signal threshold logic triggers false chain cut alerts even when the connection is stable. The developer must adjust signal tolerance levels and validation filters in the Kore firmware to verify that a cut is real before reporting it.
*   **[ ] #388: Sync "Controller Down" Status with MQTT Heartbeats**  
    *   *Explanation:* Vigil UI occasionally marks controllers as "Down" despite receiving active MQTT telemetry. The developer must update the status monitoring script to evaluate active MQTT data frames and prevent false offline flags when communication is verified.

---

## 2. Relay Control IO Operations UI Redesign [P1]

* **Owner:** `@Aakash`  
* **Duration:** 5 Days  
* **Outcome-Oriented KRA:** Deploy an updated 6-relay control UI grid that synchronizes relay ON/OFF states over MQTT with zero delay.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #402: Restoring High-Efficiency 6-Relay Grid Layout**  
    *   *Explanation:* The current 6-relay UI configuration panel is difficult to navigate, causing operators to press the wrong switches. This task requires restoring the older, highly functional grid layout stylesheet, providing large, distinct toggle buttons for each relay.
*   **[ ] #327: Correct Relay State Reporting Logic**  
    *   *Explanation:* A status mismatch occurs where relays appear "ON" in the Vigil UI even after they are turned off. The developer must fix the MQTT state feedback loop so that the UI only changes toggle positions after receiving a confirmed status acknowledgment from the physical relay board.

---

## 3. Logger Schema Standardization & UI Export [P1]

* **Owner:** `@Krutan`  
* **Duration:** 9 Days  
* **Outcome-Oriented KRA:** Deliver a unified SQL logging database schema with loading states, multi-level filters, and CSV/XLSX export functions in the UI.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #410: Add Loading Indicator for Log Queries**  
    *   *Explanation:* Operators querying large logs experience UI freezes without knowing if the process is working. This task involves adding an animated spinner overlay that displays during database fetch queries and disappears once the grid is populated.
*   **[ ] #409: Support Large Table Values in UI Grids**  
    *   *Explanation:* Very long log messages or metadata columns currently wrap incorrectly and distort the UI table structure. The developer must modify the CSS grid rules to support truncation, tooltip overlays on hover, and responsive column resizing.
*   **[ ] #408: Time Format Standardization**  
    *   *Explanation:* Logger timestamps are currently stored in a mix of UTC and local formats, making event sequencing difficult. This task requires configuring the database middleware to save all timestamps in ISO-8601 UTC format, and formatting them to local time at the UI display layer.
*   **[ ] #407: Capture Missing Critical Action Logs**  
    *   *Explanation:* The logger currently fails to record when an operator acknowledges or resets an intrusion alarm. The developer must integrate database write statements directly into the acknowledge and reset API endpoints to capture operator details, timestamps, and target sensors for security audits.
*   **[ ] #406: Multi-Level Log Filtering**  
    *   *Explanation:* Finding specific events is difficult because the UI lacks log severity filters. This task requires building multi-select dropdown filters (Info, Warning, Critical) and search fields in the UI, mapping them to parameterized SQL queries in the backend.
*   **[ ] #405: Log Message Deduplication/Throttling**  
    *   *Explanation:* During sensor outages, identical error logs spam the database, causing storage bloat and slow UI loading. The developer must implement a database log throttling script that updates a "repeat count" column for identical consecutive logs instead of writing new rows.
*   **[ ] #284: Configurator Console Log Viewer**  
    *   *Explanation:* Engineers currently have to open database access software to check configurator logs. This task requires embedding a scrollable console viewer panel directly within the configurator utility UI, pulling historical logs via a secure API.
*   **[ ] #389: Coordinate Modifications Audit Logging**  
    *   *Explanation:* Changes to sensor locations are not currently logged, creating security tracking gaps. The developer must add database write triggers to write an audit entry containing old vs. new coordinates whenever a sensor is moved on the map.

---

## 4. Liminal Kore Log Memory Leak Remediation [P0]

* **Owner:** `@Krutan`  
* **Duration:** 10 Days  
* **Outcome-Oriented KRA:** Stabilize Liminal Kore memory usage below 70% under continuous operations through automated database pruning cron tasks.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #349: Clock Drift and Date Synchronization Fix**  
    *   *Explanation:* Controllers lose date-time synchronization due to missing hardware backup batteries, causing database writes to log incorrect dates and crash the index. The developer must implement an NTP fallback routine and clock validation script that delays database writing until the system clock is verified.

---

## 5. Vigil Access via IoT SIM Connectivity [P1]

* **Owner:** `@Niraj`  
* **Duration:** 6 Days  
* **Outcome-Oriented KRA:** Establish secure remote connection tunnels to Vigil over cellular IoT SIM networks for the India region.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #108: Secure VPN Tunneling for Remote Deployments**  
    *   *Explanation:* Accessing cameras and controllers on sites without wired internet requires cellular access. This task involves configuring M2M cellular routing tables, establishing secure VPN client profiles on the controller, and testing video streams over the cellular tunnel.

---

## 6. Virtual Modbus Communication Simulator [P1]

* **Owner:** `@Krutan`  
* **Duration:** 11 Days  
* **Outcome-Oriented KRA:** Deliver a functional RS485 Modbus RTU/TCP register simulator utility allowing SIs to verify sensor communication on PLC systems.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #126: Fix address write conflicts in post-production utility**  
    *   *Explanation:* Post-production software fails to write new Modbus IDs to sensors, blocking configuration. The developer must update the serial port communication buffer settings and address write scripts to ensure ID commands are fully written and verified.
