# Q2 2026 FenSense Key Result Areas (KRAs) & Tasks

This document details the Key Result Areas (KRAs) and specific mapped tasks for the **FenSense** project during Q2 2026. The goals focus on MQTT credentials and port hardening (VAPT remediation), resolving alarm recovery sticky states, fixing UI notification stacking, and setting up the central database.

---

## 1. MQTT Credentials & Port Hardening (VAPT Remediation) [P0]

* **Owner:** `@Niraj`  
* **Duration:** 5 Days (Beta: O=3, M=5, P=7)  
* **Description:** Secure Mosquitto broker configurations by setting up unique client credentials for FenSense and Liminal-K. Modify default MQTT ports and run audits to address VAPT vulnerabilities.

### SMART KRA Definition

| Dimension | MQTT Credentials & Port Hardening KRA |
| :--- | :--- |
| **Specific** | Hardening the MQTT network architecture by configuring unique authentication profiles for FenSense and Liminal-K clients and customizing service ports. |
| **Measurable** | 100% of unauthorized MQTT connections blocked; customized broker ports operating securely; pass basic security scans. |
| **Achievable** | Update the Mosquitto configuration files (`mosquitto.conf`), implement secure password hashes, and modify Vigil configuration settings. |
| **Relevant** | Remediates critical VAPT (Vulnerability Assessment and Penetration Testing) security vulnerabilities. |
| **Time-Bound** | Complete credentials configuration and port hardening audits within 5 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#524: Mosquitto Credential Config required for FenSense and Liminal-K together**  
  * **Summary:** Establish cross-compatible MQTT login profiles that allow both FenSense and Liminal-K clients to run securely on the same broker.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#522: MQTT Port Configuration Issue While Connecting to Mosquitto Service**  
  * **Summary:** Fix default port configuration routing conflicts preventing connection stabilization.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#518: Glitch with eye icon while entering password on login page**  
  * **Summary:** Resolve UI bug on password visibility toggler to ensure standard security aesthetics.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 2. Alarm Recovery Sticky States & Notification Stacking [P0]

* **Owner:** `@Aakash`  
* **Duration:** 6 Days (Beta: O=4, M=6, P=8)  
* **Description:** Fix bugs causing alarms to remain active (sticky) after sensors recover from offline states or network drops. Adjust the CSS/JS z-index to ensure intrusion notification popups stack correctly.

### SMART KRA Definition

| Dimension | Alarm Recovery Sticky States & Notification Stacking KRA |
| :--- | :--- |
| **Specific** | Fix UI alarm recovery logic so sticky alert states clear automatically upon connection recovery, and fix overlapping visual z-index layouts on overlay popups. |
| **Measurable** | Alarms clear automatically within 2 seconds of sensor recovery; notification alert cards stack cleanly without visual layout breaking. |
| **Achievable** | Adjust front-end state management in Vigil, optimize MQTT alarm restoration triggers, and modify notification card CSS classes. |
| **Relevant** | Prevents operators from dealing with stale alarms and unreadable layout overlays during active site threats. |
| **Time-Bound** | Resolve states logic and layout defects within 6 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#516: Network drop leaves alarm active after reconnection**  
  * **Summary:** Sensors turning orange during drops remain in alarm state even after connection recovers.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#515: Controller offline alarm continues after sensors return online**  
  * **Summary:** Clear offline alarms automatically once sensor data flows resume.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#496: Notification pop-up breaks/overlaps incorrectly during intrusion events**  
  * **Summary:** Resolve CSS layout/z-index alignment issues with multiple alerts stacked in the view.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#523: FencePCB Alarms Not Received During Long Vigil Alarm Sessions**  
  * **Summary:** Debug event listener queues to prevent alarm drop-offs during continuous alerts.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#517: UI glitch in data graph in sensor properties (not properly visible)**  
  * **Summary:** Adjust graph layout constraints in properties panel to display values correctly.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#525: FencePCB Icon Missing from FenSense Map**  
  * **Summary:** Restore missing device layout symbols on the Vigil interactive map.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#402: KP Threshold Update Failure Over MQTT**  
  * **Summary:** Resolve communication failures preventing threshold modifications from applying over the air.  
  * **Status:** New | **Assignee:** Mayur Vishnu Parulekar
- [ ] **#426: Sensor KP values are 0 (no detection) under Kakinada deployment**  
  * **Summary:** Fix system hang causing telemetry values to freeze at zero, requiring manual reboot.  
  * **Status:** Needs Info | **Assignee:** Mayur Vishnu Parulekar

---

## 3. General Configurations, Triggers & Camera Integrations [P1]

* **Owner:** `@Aakash` / `@Niraj`  
* **Duration:** Under Vigil General Tasks  
* **Description:** Troubleshoot camera input fields, geo-coordinate bounds, trigger saving behaviors, and live visualizer modules.

### Mapped Tasks (Taiga Issues)
- [ ] **#212: "Trigger Set Live Visualization" feature is not working**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#217: Duplicate trigger entries are currently allowed**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#216: Deleting a trigger requires manual page refresh**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#218: Updating a trigger requires manual page refresh**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#205: Camera config saving empty input to DB without warning**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#206: Camera IP Address input field allows non-numeric characters**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#207: Latitude/Longitude fields do not allow negative values**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#208: Camera port field allows negative numbers**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#209: Camera details cannot be saved even with correct inputs**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#214: Pan, Tilt, Zoom fields should be read-only (auto-generated)**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`
- [ ] **#337: Camera service shows as running in Vigil UI after turning off**  
  * **Status:** Ready for test | **Assignee:** `@Niraj`

---

## 4. FenSense & WeldSense Central Database Setup [P1]

* **Owner:** `@Niraj`  
* **Duration:** 12 Days (Beta: O=8, M=12, P=16)  
* **Description:** Design and set up a central database service to consolidate distributed logs, warranty information, and license details. Index logs from FenSense and WeldSense for cross-device tracking.

### SMART KRA Definition

| Dimension | Central Database Setup KRA |
| :--- | :--- |
| **Specific** | Create and configure a central SQL database service for FenSense and WeldSense installations to track logs, device licenses, and hardware warranty details. |
| **Measurable** | Successful database migrations, index creation, and queries fetching unified logs from separate devices. |
| **Achievable** | Build on top of current PostgreSQL/SQLite structures, deploying a centralized logger daemon and synchronization service. |
| **Relevant** | Crucial for enterprise deployments needing single-pane views over multiple separate control panels. |
| **Time-Bound** | Complete schema definitions, synchronization backend, and UI integration within 12 days. |
