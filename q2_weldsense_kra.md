# Q2 2026 WeldSense Key Result Areas (KRAs) & Tasks

This document outlines the Key Result Areas (KRAs) and detailed task breakdowns for the **WeldSense** project in Q2 2026. The focus is entirely on outcomes and deliverables rather than the engineering effort.

---

## 1. WeldSense Code Stabilization & UI Feature Parity [P0]

* **Owner:** `@Aakash`  
* **Duration:** 10 Days  
* **Outcome-Oriented KRA:** Achieve 100% UI feature parity between WeldSense and Liminal-K/FenSense, including rotatable icons, custom IP config, and Arm Zone controls in Vigil.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #385: Default IP Address Issue Resolution**  
    *   *Explanation:* The WeldSense configuration currently defaults to the `192.169.x.x` subnet instead of the standard `192.168.x.x` IP subnet. This breaks network routing and blocks integration with standard Vigil configurations. The task requires modifying the default IP template within the backend configuration scripts to ensure all newly scanned sensors receive a `192.168.x.x` address out-of-the-box, enabling seamless communication.
*   **[ ] #382: Arm Zone Integration in Vigil UI**  
    *   *Explanation:* Users currently cannot control or toggle alarm zones specifically for WeldSense hardware from the main dashboard. This task requires building front-end toggle components that allow security operators to arm or disarm individual weld zones. The backend API must handle these requests and update sensor states immediately over MQTT.
*   **[ ] #381: Remove Liminal-K Log Redundancies**  
    *   *Explanation:* A bug causes the WeldSense logging module to output strings containing reference to `'LiminalKManager'`. This confuses operators during troubleshooting. The developer must audit WeldSense logging classes, remove legacy code leftovers from the Liminal-K codebase, and ensure logs strictly output WeldSense-specific identifiers.

---

## 2. Triggers Bug Remediation & Duplicate Prevention [P0]

* **Owner:** `@Niraj`  
* **Duration:** 5 Days  
* **Outcome-Oriented KRA:** Deliver validation logic that prevents duplicate sensor trigger configurations, eliminating double event alerts in Vigil.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #391: Duplicate Trigger Config Warnings**  
    *   *Explanation:* The user interface currently allows SIs to create multiple duplicate triggers for the same sensor without warnings. This results in visual alert clutter. This task requires writing validation checks in the React front-end and controller endpoints to intercept duplicate payloads, trigger a warning dialog, and reject the submission if the rule already exists.
*   **[ ] #388: Backend Duplicate Trigger Rejection**  
    *   *Explanation:* While UI warnings prevent manual errors, backend database controllers must also enforce safety checks to block programmatic duplicates. This task requires implementing database-level unique constraints and API controllers validation queries that reject duplicate sensor-trigger inserts, returning a descriptive error code.
*   **[ ] #390: Restore Trigger Action for "Trigger Event"**  
    *   *Explanation:* A bug prevents the "Trigger Event" action from initiating downstream commands (like PTZ targeting or relay toggles) when an intrusion occurs. The task requires debugging the event-action dispatcher to ensure that when a trigger threshold is breached, the correct JSON payload is parsed and dispatched successfully to the target devices.
*   **[ ] #389: Implement "Copy Trigger" Configuration Shortcut**  
    *   *Explanation:* SIs currently waste time configuring identical rules for dozens of perimeter sensors. This task requires building a "Copy Trigger" button in the configurator UI that replicates all settings, threshold rules, and target outputs from one sensor to a multi-select list of other sensors, accelerating deployment speed.

---

## 3. WeldSense UI/UX Defect Resolution [P1]

* **Owner:** `@Aakash`  
* **Duration:** 8 Days  
* **Outcome-Oriented KRA:** Deliver a fully functional WeldSense properties panel showing accurate live/historical KP graphs and direct map locator navigation.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #387: Live KP Telemetry View in Sensor Properties**  
    *   *Explanation:* Operators lack real-time feedback on physical sensor metrics (tilt, voltage, temperature) while looking at properties panels. This task requires subscribing the React properties panel to live MQTT telemetry channels, displaying updating numeric gauges, and ensuring the interface loads instantly.
*   **[ ] #383: Historical KP Threshold Graph Plotting**  
    *   *Explanation:* The historical graph panel currently fails to display sensor data values relative to configured KP thresholds. This task requires mapping database records to a charting library (like Chart.js/Recharts), rendering line graphs of historical values, and drawing clear horizontal boundary lines indicating threshold breaches.
*   **[ ] #384: Historical Logs Export Utility**  
    *   *Explanation:* Operators have no way to extract historical sensor trend logs for third-party audits. This task requires developing an exporter function in the graph UI that queries the database for selected timeframes and generates downloadable, formatted CSV or XLSX spreadsheets.
*   **[ ] #349: Direct Map Locator Focus on Return**  
    *   *Explanation:* After checking sensor graphs, operators lose track of where the sensor is positioned on the main map. This task requires writing a callback function that, upon closing the detail graphs, centers the Vigil map view onto the specific sensor's coordinates and applies a blinking highlight animation.
*   **[ ] #348: Standardize Log Message String Formats**  
    *   *Explanation:* WeldSense log records currently store random formatting, making parsing difficult. The developer must rewrite log formatting modules to use the standardized SQL logger schema, containing consistent fields for timestamp, sensor ID, event type, and value readings.

---

## 4. Redundant Setup Physical Testing & Cut Simulation [P0]

* **Owner:** `@Krutan`  
* **Duration:** 7 Days  
* **Outcome-Oriented KRA:** Validate 100% detection rate on physical WeldSense redundant channel failovers, verified via cut simulation and signed test sheets.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #386: Resolve Dual-Channel Scanning Conflicts**  
    *   *Explanation:* In redundant hardware setups, having both Channel-1 and Channel-2 services scanning simultaneously causes read-errors. The developer must implement orchestration code that automatically suspends Channel-2 scanning queries when Channel-1 executes scan requests, preventing data collisions.
*   **[ ] #202: Execute Physical Redundant Cut Simulations**  
    *   *Explanation:* The software failover logic must be validated against real physical cut events. This task requires the team to configure the office test kit, perform a sequence of physical wire-cuts, and document that the secondary channel immediately picks up the intrusion alarm when the primary channel fails.
*   **[ ] #199: Procurement of WeldSense Testing Hardware**  
    *   *Explanation:* Completing redundant testing requires additional physical boards, power blocks, and wires in the office lab. The owner must request and track the physical delivery of these components from the production department.
*   **[ ] #296: Refine Cut Configuration Parameters**  
    *   *Explanation:* Current cut detection settings trigger false alarms due to signal noise. The developer must update default configuration values for cut duration, resistance thresholds, and filter windows based on raw test-kit data.
*   **[ ] #200: Procurement of Shielded 5-Pin Moulded Connectors**  
    *   *Explanation:* Signal noise on redundant channels is tracked to unshielded connectors. This task involves purchasing high-quality shielded 5-pin connectors and soldering them onto the demo kit to test noise levels.
*   **[ ] #287: Identify Abs Tube for Fence Cabling Routing**  
    *   *Explanation:* Exposed cables during test cycles are prone to damage. This task requires sourcing and selecting standard ABS conduit tubes to neatly route and protect redundant sensor lines.

---

## 5. WeldSense 7-Stage Handover & TPS Sign-off [P0]

* **Owner:** `@Niraj`  
* **Duration:** 7 Days  
* **Outcome-Oriented KRA:** Secure written TPS sign-off for WeldSense handover by executing the formal 7-stage PMP training and assessment process.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #197: Team Training on Codebase Architecture**  
    *   *Explanation:* The support and solutions teams cannot maintain WeldSense installations without code training. This task requires organizing and conducting technical walkthrough sessions covering WeldSense, Liminal Kore, and Configurator controllers, with all sessions recorded for future onboarding.
