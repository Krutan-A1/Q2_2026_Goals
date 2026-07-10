# Q2 2026 FenSense Key Result Areas (KRAs) & Tasks

This document outlines the Key Result Areas (KRAs) and detailed task breakdowns for the **FenSense** project in Q2 2026. The focus is entirely on outcomes and deliverables rather than the engineering effort.

---

## 1. MQTT Credentials & Port Hardening (VAPT Remediation) [P0]

* **Owner:** `@Niraj`  
* **Duration:** 5 Days  
* **Outcome-Oriented KRA:** Achieve VAPT compliance for MQTT brokers by deploying unique client credentials and secure customized port configurations.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #524: Mosquitto Authentication Separations**  
    *   *Explanation:* The MQTT broker currently runs without individual authentication profiles, allowing any local device to intercept messages. This task requires modifying `mosquitto.conf` to disable anonymous access and setting up unique username/password pairs for FenSense and Liminal-K controllers to secure client communications.
*   **[ ] #522: Custom Port Configuration**  
    *   *Explanation:* Default MQTT ports are flagged as major security risks. This task requires updating the Mosquitto configuration and Vigil configuration templates to use secure, non-standard communication ports, making unauthorized scanning more difficult.
*   **[ ] #518: Login Page Password Toggler Fix**  
    *   *Explanation:* A UI bug prevents the eye icon on the login form from correctly toggling password visibility. This task requires updating the React state toggle logic and replacing the icon image assets to ensure standard functionality.

---

## 2. Alarm Recovery Sticky States & Notification Stacking [P0]

* **Owner:** `@Aakash`  
* **Duration:** 6 Days  
* **Outcome-Oriented KRA:** Resolve stuck alarms after sensor recovery and ensure multiple intrusion popups stack cleanly in z-index without visual overlap.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #516: Stale Alarm Cleanup on Reconnection**  
    *   *Explanation:* When connection dropouts cause sensors to turn orange, the UI remains in an active alarm state even after connection recovers. The developer must rewrite the connection monitoring state logic to check device heartbeat frames and automatically trigger an alarm-clear callback once connection is restored.
*   **[ ] #515: Auto-Clear Controller Offline Alarms**  
    *   *Explanation:* Offline alerts trigger alarm notifications that remain active after the controller comes back online. This task requires writing validation checks that verify sensor data streams and clear the offline alarms.
*   **[ ] #496: UI Overlay z-index Stacking Fix**  
    *   *Explanation:* During multi-sensor intrusion events, alarm popups overlap and block other UI controls. The developer must update the alert card CSS styling to implement a clean stacking grid layout (e.g., toast container) with correct z-index parameters.
*   **[ ] #523: Event Queue Hardening for Continuous Alarms**  
    *   *Explanation:* During prolonged alarm sessions, the MQTT event queue drops incoming messages, causing missed alarm updates. This task requires refactoring the backend listener queue to buffer events in memory and prevent data loss.
*   **[ ] #517: Properties Panel Graph Layout Adjustments**  
    *   *Explanation:* The charting canvas wraps incorrectly inside the properties panel, blocking graph labels. The developer must adjust the CSS dimensions and padding properties in the charting library wrapper to ensure graphs are fully visible on all screens.
*   **[ ] #525: Missing FencePCB Map Icon Fix**  
    *   *Explanation:* The FencePCB device node is missing from the Vigil map layout. This task requires uploading the correct SVG icon to the asset folder and updating the map renderer to display the icon at its configured coordinates.
*   **[ ] #402: Verify KP Threshold Updates over MQTT**  
    *   *Explanation:* Changes to KP thresholds made in the UI occasionally fail to apply to the sensor due to MQTT timeout issues. This task requires implementing a retry mechanism in the settings publisher to confirm receipt of the updated configurations.
*   **[ ] #426: Telemetry Freeze Root Cause Remediation**  
    *   *Explanation:* On the Kakinada site, sensor values occasionally freeze at zero, requiring a system reboot. The developer must optimize the sensor data processing loop and write error recovery handlers to restart the service automatically during freezes.

---

## 3. General Configurations, Triggers & Camera Integrations [P1]

* **Owner:** `@Aakash` / `@Niraj`  
* **Duration:** Under Vigil General Tasks  
* **Outcome-Oriented KRA:** Deliver validated camera configuration fields and trigger execution workflows, ensuring correct UI saving and live visualizer updates.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #212: Restore "Trigger Set Live Visualization"**  
    *   *Explanation:* The live trigger visualizer tool currently fails to draw alert vectors and boundaries on the camera view. This task requires debugging the canvas overlay rendering script to draw configuration boundaries on active RTSP video feeds.
*   **[ ] #217: Prevent Duplicate Trigger Configurations**  
    *   *Explanation:* SIs can accidentally save duplicate triggers for the same camera events. The developer must add validation checks to block duplicates and alert the user.
*   **[ ] #216 & #218: Auto-Refresh UI on Trigger Modification/Deletion**  
    *   *Explanation:* Operators must manually refresh the web page to see updates when deleting or editing triggers. The developer must implement React state updates to refresh the trigger lists immediately upon backend confirmation.
*   **[ ] #205: Camera Configuration Form Validation**  
    *   *Explanation:* The configuration database accepts empty inputs, causing crashes during stream routing. This task requires adding form-validation checks in the UI and database schemas to prevent saving empty configurations.
*   **[ ] #206: IP Field Numeric Validation**  
    *   *Explanation:* The IP input field accepts letters, leading to network connection errors. The developer must add input masks and regex validation rules to only accept standard IP formats.
*   **[ ] #207: Allow Negative Latitude/Longitude Inputs**  
    *   *Explanation:* Coordinate fields reject negative values, blocking configuration for sites in the Southern/Western hemispheres. This task requires updating the form validation rules to accept negative numbers.
*   **[ ] #208: Block Negative Port Values**  
    *   *Explanation:* The camera port field accepts negative numbers, leading to connection failures. The developer must limit the input field to valid port numbers (0 to 65535).
*   **[ ] #209: Verify Camera Details Saving Logic**  
    *   *Explanation:* The UI fails to write camera configurations to the database even when all inputs are correct. The developer must debug SQL write transactions to ensure all camera inputs are saved correctly.
*   **[ ] #214: Read-Only PTZ Fields**  
    *   *Explanation:* Users can manually edit PTZ coordinates, causing configuration drift. This task requires setting the coordinate fields to read-only, allowing updates only through the auto-generation scripts.
*   **[ ] #337: Sync Camera Service States**  
    *   *Explanation:* The Vigil dashboard continues to show the camera service as running even after it has been stopped. The developer must update the status checker script to verify the service daemon process directly before updating the UI status.

---

## 4. FenSense & WeldSense Central Database Setup [P1]

* **Owner:** `@Niraj`  
* **Duration:** 12 Days  
* **Outcome-Oriented KRA:** Deliver a central database service indexing distributed logs, licensing, and warranty tracking across FenSense and WeldSense devices.

### Mapped Tasks (Detailed Explanations)

*   **[ ] Unified Log Consolidation and Database Sync**  
    *   *Explanation:* Logging databases are currently isolated on each device, making site-wide security audits difficult. This task requires building a central database synchronization daemon that aggregates log records from all devices into a central server.
*   **[ ] Warranty and Licensing Tracking Schemas**  
    *   *Explanation:* There is no unified system to track device hardware warranties and licenses. This task requires designing database tables to store device serial numbers, warranty terms, license keys, and expiration dates, with automated warnings for expiring licenses.
