# Q2 2026 Liminal-K Key Result Areas (KRAs) & Tasks

This document details the Key Result Areas (KRAs) and specific mapped tasks for the **Liminal-K** project during Q2 2026. The goals focus on alarm indicator fixes, relay control UI redesign, logger schema standardization, memory leak remediation, IoT SIM integration, and a virtual Modbus simulator.

---

## 1. Hardware Alarm Indicators & Audio Disconnect Fixes [P0]

* **Owner:** `@Aakash`  
* **Duration:** 4 Days (Beta: O=2, M=4, P=6)  
* **Description:** Resolve issues in Liminal-K where audio alarms and chain cut/disconnect icons do not trigger or display when the sensor is directly connected to the Kore controller.

### SMART KRA Definition

| Dimension | Hardware Alarm Indicators & Audio Disconnect Fixes KRA |
| :--- | :--- |
| **Specific** | Fix UI status and audio alarm bugs when sensors are directly connected to the Kore controller. Ensure chain cut/disconnect alerts fire accurately. |
| **Measurable** | 100% accuracy on chain disconnect icon representation in the UI, and audio alerts triggering within 1 second of disconnect events. |
| **Achievable** | Update event mappings in Vigil backend handlers and align status payloads from Kore. |
| **Relevant** | Restores vital visual and audio status warnings to operators when field hardware disconnects. |
| **Time-Bound** | Implement fixes and verify direct-connection behavior within 4 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#404: No Chain Cut/Disconnect Indication (v3.1.15.11)**  
  * **Summary:** Fix the missing chain cut/disconnect indicator icon on Vigil UI when sensor is directly connected to Kore.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#403: No Audio Alarm on Chain Disconnect (v3.1.15.11)**  
  * **Summary:** Audio alert fails to play upon physical line disconnection.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#386: False chain cut shown in Vigil UI**  
  * **Summary:** Resolve UI bug showing false positive cut indicators on active sensors.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#388: False "Controller Down" status in Vigil UI despite active MQTT data**  
  * **Summary:** Sync UI status indicator to reflect actual MQTT connection heartbeat.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 2. Relay Control IO Operations UI Redesign [P1]

* **Owner:** `@Aakash`  
* **Duration:** 5 Days (Beta: O=3, M=5, P=7)  
* **Description:** Redesign the 6-Relay panel IO operations UI grid to restore the look, feel, and usability of the previous version. Ensure status indicators correctly reflect ON/OFF states over MQTT.

### SMART KRA Definition

| Dimension | Relay Control IO Operations UI Redesign KRA |
| :--- | :--- |
| **Specific** | Redesign the 6-Relay UI control layout inside Vigil to match the ergonomics of the older version, resolving state out-of-sync bugs. |
| **Measurable** | Deployed 6-Relay grid panel showing immediate visual state changes upon toggling, validated with correct physical relay actuation. |
| **Achievable** | Restore CSS/HTML components from the older layout version and hook them up to the current MQTT relay controllers. |
| **Relevant** | Resolves operator confusion about whether relays are active or inactive. |
| **Time-Bound** | Complete UI redesign and state logic synchronization within 5 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#402: 6-Relay UI Improvement**  
  * **Summary:** Redesign IO Operation UI layout to match usability of the older, high-efficiency grid layout.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#327: Relay control system shows sensors "ON" when turned off**  
  * **Summary:** Correct state reporting logic over MQTT to prevent stale/incorrect ON indicators.  
  * **Status:** Ready for test | **Assignee:** `@Krutan`

---

## 3. Logger Schema Standardization & UI Export [P1]

* **Owner:** `@Krutan`  
* **Duration:** 9 Days (Beta: O=6, M=9, P=12)  
* **Description:** Standardize the logger database schema, implement multiple log filters, and add UI loading indicators. Enable robust SQL filtering and log export options directly from the configurator interface.

### SMART KRA Definition

| Dimension | Logger Schema Standardization & UI Export KRA |
| :--- | :--- |
| **Specific** | Unify database schemas for system logs, add loading animations, resolve format issues, and implement comprehensive search filters with export controls. |
| **Measurable** | Unified SQL logger schema, UI loading indicator during pagination, date-time sync, and functioning export button (CSV/XLSX). |
| **Achievable** | Standardize SQL tables, implement query logic in Vigil backend, and construct exporter scripts. |
| **Relevant** | Crucial for historical event auditing, performance tracking, and security review. |
| **Time-Bound** | Deliver standardized schemas and export options within 9 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#410: Add a Loading Indicator for Viewing Logs**  
  * **Summary:** Improve UX by showing loading states during query execution.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#409: Handle Large Row and Column Values in the UI**  
  * **Summary:** Prevent UI layouts from wrapping or breaking when displaying large data cells.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#408: Inconsistent Time Format in Logs**  
  * **Summary:** Standardize log timestamps to a uniform UTC/Local format.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#407: Missing Intrusion, Acknowledge, and Reset Logs**  
  * **Summary:** Ensure the audit database catches and saves all critical operator actions.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#406: Add Multiple Log Level Filters**  
  * **Summary:** Allow operators to filter logs by Severity (Info, Warning, Critical) and Event Type.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#405: Repetitive Log Messages in Log History**  
  * **Summary:** Implement deduplication or throttling logic for identical consecutive log statements.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#284: Historical logs displayed in configurator**  
  * **Summary:** Expose historical query logs directly inside the configurator console.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#389: Reflect sensor location change in configurator logs**  
  * **Summary:** Add audit logs when sensor coordinates/locations are updated.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 4. Liminal Kore Log Memory Leak Remediation [P0]

* **Owner:** `@Krutan`  
* **Duration:** 10 Days (Beta: O=7, M=10, P=13)  
* **Description:** Address database bloat and memory leaks on the Liminal Kore controller causing system hangs. Deploy log database compression and set up cron tasks for automated log pruning.

### SMART KRA Definition

| Dimension | Liminal Kore Log Memory Leak Remediation KRA |
| :--- | :--- |
| **Specific** | Debug and eliminate memory leaks on the Liminal Kore controller. Build database pruning and compaction algorithms. |
| **Measurable** | Under stress testing, system memory usage remains below 70% stable; automated database cron tasks prune entries successfully. |
| **Achievable** | Implement automatic log pruning cron jobs, database vaccuum/compaction, and optimize query cache sizes. |
| **Relevant** | Critical to prevent controller freezing and ensure continuous 24/7 uptime in field deployments. |
| **Time-Bound** | Complete leak profiling, cron scripts, database configurations, and stabilization within 10 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#349: Time Synchronization Issue Due to Missing Battery Cell**  
  * **Summary:** Address controller hangs and incorrect date ordering caused by clock drift/lack of hardware battery backup.  
  * **Status:** New | **Assignee:** TANAY ASH

---

## 5. Vigil Access via IoT SIM Connectivity [P1]

* **Owner:** `@Niraj`  
* **Duration:** 6 Days (Beta: O=4, M=6, P=8)  
* **Description:** Configure and test cellular modem specifications for India region M2M IoT SIM connectivity. Establish secure VPN/port tunneling to allow remote connection and alert routing to Vigil.

### SMART KRA Definition

| Dimension | Vigil Access via IoT SIM Connectivity KRA |
| :--- | :--- |
| **Specific** | Configure and validate remote access routes to Vigil using cellular IoT modems and custom India-region APN/SIM credentials. |
| **Measurable** | Establish a secure remote VPN/port tunnel that stays connected and successfully transfers alarm alerts. |
| **Achievable** | Work with cellular network providers, configure routing rules, and deploy VPN clients. |
| **Relevant** | Enables remote deployments to report alerts directly without requiring local Ethernet/Wi-Fi infrastructure. |
| **Time-Bound** | Secure tunnel testing, SIM routing confirmation, and setup completed within 6 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#108: Remote access setup with native camera integration (USA/India Team)**  
  * **Summary:** Deploy cellular SIM routing profiles and port forwards to access live cameras remotely.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 6. Virtual Modbus Communication Simulator [P1]

* **Owner:** `@Krutan`  
* **Duration:** 11 Days (Beta: O=8, M=11, P=14)  
* **Description:** Develop a standalone Modbus RTU/TCP register simulator utility with a clean UI. Allow SIs and engineers to simulate RS485 sensor data packets for direct integration with Modbus-compliant PLCs.

### SMART KRA Definition

| Dimension | Virtual Modbus Communication Simulator KRA |
| :--- | :--- |
| **Specific** | Design and build a virtual Modbus RTU/TCP utility that simulates sensor register maps (tilt, cut, temperature) over an RS485 line. |
| **Measurable** | Deployed UI utility allowing SIs to toggle sensor data registers and verify PLC capture via Modbus requests. |
| **Achievable** | Use Modbus library protocols, mapped registry dictionaries, and standard electron or web UI styling. |
| **Relevant** | Greatly simplifies installation testing and validation for systems integrating with client PLC automation networks. |
| **Time-Bound** | Complete protocol development, GUI build, and validation testing within 11 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#126: Unable to change ID through Liminal-K post-production utility software**  
  * **Summary:** Resolve address writing conflicts in post-production utility scripts.  
  * **Status:** New | **Assignee:** Unassigned
