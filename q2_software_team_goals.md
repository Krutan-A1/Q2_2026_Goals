# Q2 2026 - Second Quarter 2026 - Q2
## Project quarterly planner

**Team**: Software  
**Team Members**: Niraj Rana, Krutan Lakeshri, Aakash Sharma  
**Last Updated**: July 10, 2026  

________________

## 1. Project Governance & PMP Framework Application

This plan applies formal Project Management Professional (PMP) standards to the Software Team's execution during Q2 2026. The scope is limited strictly to **stabilization, integration, testing, security remediation, and handover** of existing projects, with **zero new feature developments**.

### A. Work Breakdown Structure (WBS)
Tasks are decomposed to Level 3 (Work Packages) with explicit **Start Nodes** (inputs/triggers) and **End Nodes** (deliverables/proof of finish).

### B. Activity Duration Estimation (Beta Distribution)
Durations are estimated in **Days** using the PMP Three-Point Estimate formula:
$$\text{Duration} = \frac{O + 4M + P}{6}$$
*(where $O = \text{Optimistic}$, $M = \text{Most Likely}$, $P = \text{Pessimistic}$)*. All estimates include a **10% contingency buffer** to absorb technical risks.

### C. Monitoring & Control: The Four Blocker CAD Review Method
Progress will be reviewed bi-weekly using the Four Blocker CAD framework:
1.  **Block 1 (Trendline):** Comparison of planned vs. actual task burn-down.
2.  **Block 2 (Waterfall):** Decomposition of schedule variance (SV) and cost variance (CV).
3.  **Block 3 (Pareto):** 80/20 analysis of root causes for blocking issues or regression bugs.
4.  **Block 4 (Action Plans):** Immediate corrective actions and long-term process updates.

________________

## 2. RSA Integration
Focuses on VMS certifications, licensing, up-gradations, and level-3 type sensors.

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Genetec WebSDK VMS Integration & Certification Prep [P0]**<br>• *Start Node:* Genetec WebSDK documentation, API keys, and existing SDK draft.<br>• *End Node:* Live stream connection on Genetec Security Desk and successful camera trigger tests on event injection.<br>• *Duration:* 12 Days (Beta: O=8, M=11, P=20)<br>• *Description:* Build a secure Genetec integration using the WebSDK to map and trigger alarms for Liminal-K, FenSense, and WeldSense. Develop authentication, session recovery, and event synchronization for operator control on the Genetec Security Desk. | `@Aakash` |
| **Milestone XProtect Integration & Certification Prep [P0]**<br>• *Start Node:* Milestone SDK configuration, existing C++ wrapper, and issue #298 / #361 details.<br>• *End Node:* Validated Milestone integration package and passing test checklist for XProtect Client SDK.<br>• *Duration:* 14 Days (Beta: O=10, M=13, P=22)<br>• *Description:* Update the Milestone XProtect SDK client integration using the C++ wrapper to map Kore alarms, fence cuts, and WeldSense events. Ensure compatibility with the Milestone 2025/26 releases and complete the official SDK certification checklist. | `@Krutan` |

________________

## 3. Vigil
Covers main codebase enhancements, bug fixing, and stabilization for WeldSense, Liminal K, and FenSense.

### A. WeldSense (Epic #141 Follow-up)
*All tasks focus on stabilizing current Q1 releases (Rating 2 to 4) and fixing critical regressions.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **WeldSense Code Stabilization & UI Feature Parity [P0]**<br>• *Start Node:* Current WeldSense UI and configurator code.<br>• *End Node:* Feature parity release with FenSense/Liminal-K, including WeldSense Icon, audio alarms, and notifications.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Description:* Refactor and stabilize WeldSense UI/Configurator code to match features present in FenSense and Liminal-K. Add features like rotatable icons, audio alarms, default IP routing, and arm zone controls to Vigil. | `@Aakash` |
| **Triggers Bug Remediation & Duplicate Prevention [P0]**<br>• *Start Node:* Issues #388, #390, #391.<br>• *End Node:* Code merged with trigger verification logic that validates and rejects double events.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Description:* Troubleshoot and remediate bugs in the trigger actions that cause double event firing. Implement code-level verification logic to validate and reject duplicate triggers configured for the same sensor. | `@Niraj` |
| **WeldSense UI/UX Defect Resolution [P1]**<br>• *Start Node:* Issues #349, #383, #387.<br>• *End Node:* Properties UI panel rendering historical and live KP values correctly; locator returns directly to map viewport.<br>• *Duration:* 8 Days (Beta: O=5, M=8, P=11)<br>• *Description:* Resolve defects in the WeldSense historical and live KP threshold graphs, ensuring accurate rendering of data. Fix log message formatting and improve map navigation when returning from detail panels. | `@Aakash` |
| **Redundant Setup Physical Testing & Cut Simulation [P0]**<br>• *Start Node:* Redundant hardware setup in office and issues #199, #202.<br>• *End Node:* Completed test log sheets showing 100% detection rate on simulated cuts under channel redundancy.<br>• *Duration:* 7 Days (Beta: O=4, M=7, P=10)<br>• *Description:* Use the redundant hardware setup to run extensive physical tests and cut simulations. Document results on test log sheets to verify channel redundancy functionality and resolve scanning issues. | `@Krutan` |

### B. Camera & Drone
*Focuses on fixing integration defects on active systems.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Sanjan Camera Preset Bug Resolution [P1]**<br>• *Start Node:* Issue #395 (presets failing to save/recall on Sanjan camera).<br>• *End Node:* Preset verification logs showing correct database storage and successful camera tour routing.<br>• *Duration:* 3 Days (Beta: O=2, M=3, P=4)<br>• *Description:* Fix the defect preventing camera presets from saving and recalling on Sanjan cameras. Validate that preset positions are correctly stored in the database and tour routing functions without errors. | `@Aakash` |
| **Vigil Lag Optimization (Ahmed KSA Client Support) [P1]**<br>• *Start Node:* Issue #330 (lag and UI sluggishness reports from Ahmed).<br>• *End Node:* Render pipeline optimizations completed with web console frame rate stabilized above 30 FPS.<br>• *Description:* Optimize the video and event rendering pipeline in Vigil to address sluggishness reported by the client. Target and resolve rendering bottlenecks to stabilize the web console frame rate above 30 FPS. | `@Aakash` |

### C. Liminal K
*Focuses on log storage stability, hardware indicators, and SIM access.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Hardware Alarm Indicators & Audio Disconnect Fixes [P0]**<br>• *Start Node:* Issues #403, #404 (missing chain cut/disconnect indicators when connected to Kore).<br>• *End Node:* Audio alarms and disconnect icons triggering accurately in direct connection mode.<br>• *Duration:* 4 Days (Beta: O=2, M=4, P=6)<br>• *Description:* Resolve issues in Liminal-K where audio alarms and chain cut/disconnect icons do not trigger or display when the sensor is directly connected to the Kore controller. | `@Aakash` |
| **Relay Control IO Operations UI Redesign [P1]**<br>• *Start Node:* Issue #402 (restoring older layout usability).<br>• *End Node:* High-efficiency grid layout approved and deployed for the 6-Relay panel.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Description:* Redesign the 6-Relay panel IO operations UI grid to restore the look, feel, and usability of the previous version. Ensure status indicators correctly reflect ON/OFF states over MQTT. | `@Aakash` |
| **Logger Schema Standardization & UI Export [P1]**<br>• *Start Node:* Issues #348, #384, #405, #406, #407, #408 (loading indicators, multiple filters, time synchronization, export).<br>• *End Node:* Unified logging format in SQL schema with UI export functions and robust filtering.<br>• *Duration:* 9 Days (Beta: O=6, M=9, P=12)<br>• *Description:* Standardize the logger database schema, implement multiple log filters, and add UI loading indicators. Enable robust SQL filtering and log export options directly from the configurator interface. | `@Krutan` |
| **Liminal Kore Log Memory Leak Remediation [P0]**<br>• *Start Node:* Issue #430 (database growth causing controller hangs).<br>• *End Node:* Deployed log database compression and automated pruning cron script; memory usage monitored stable under 70%.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Description:* Address database bloat and memory leaks on the Liminal Kore controller causing system hangs. Deploy log database compression and set up cron tasks for automated log pruning. | `@Krutan` |
| **Vigil Access via IoT SIM Connectivity [P1]**<br>• *Start Node:* India region IoT SIM configurations and cellular modem specifications.<br>• *End Node:* Successful remote connection testing over cellular network using secure VPN/port tunnel.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Description:* Configure and test cellular modem specifications for India region M2M IoT SIM connectivity. Establish secure VPN/port tunneling to allow remote connection and alert routing to Vigil. | `@Niraj` |
| **Virtual Modbus Communication Simulator [P1]**<br>• *Start Node:* Modbus register maps for LK, WeldSense, and FenSense.<br>• *End Node:* Deployed standalone UI utility over RS485 channel allowing engineers to simulate sensor data packets.<br>• *Duration:* 11 Days (Beta: O=8, M=11, P=14)<br>• *Description:* Develop a standalone Modbus RTU/TCP register simulator utility with a clean UI. Allow SIs and engineers to simulate RS485 sensor data packets for direct integration with Modbus-compliant PLCs. | `@Krutan` |

### D. FenSense
*Focuses on security, stability, and alarm recovery bugs.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **MQTT Credentials & Port Hardening (VAPT Remediation) [P0]**<br>• *Start Node:* Issues #522, #524 (MQTT credentials conflict and port configuration bugs).<br>• *End Node:* Mosquitto config secured with unique client credentials; default ports modified and audited.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Description:* Secure Mosquitto broker configurations by setting up unique client credentials for FenSense and Liminal-K. Modify default MQTT ports and run audits to address VAPT vulnerabilities. | `@Niraj` |
| **Alarm Recovery Sticky States & Notification Stacking [P0]**<br>• *Start Node:* Issues #496, #515, #516 (alarms remaining active after recovery; UI overlays distorted).<br>• *End Node:* Automated alarm clear logic running upon sensor restore; popups stack cleanly in z-index.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Description:* Fix bugs causing alarms to remain active (sticky) after sensors recover from offline states or network drops. Adjust the CSS/JS z-index to ensure intrusion notification popups stack correctly. | `@Aakash` |

### E. Central Database
| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **FenSense & WeldSense Central Database Setup [P1]**<br>• *Start Node:* Multi-device schema and warranty/license tracking requirements.<br>• *End Node:* Central DB service indexing and consolidating distributed logs, warranty information, and licenses.<br>• *Duration:* 12 Days (Beta: O=8, M=12, P=16)<br>• *Description:* Design and set up a central database service to consolidate distributed logs, warranty information, and license details. Index logs from FenSense and WeldSense for cross-device tracking. | `@Niraj` |

### F. Product Visualization
| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Site Image Overlay Tool [P1]**<br>• *Start Node:* Product visual library and client site images.<br>• *End Node:* Integrated sales-team tool inside Vigil allowing visual superimposition of products (fences/gates) on client site images.<br>• *Duration:* 8 Days (Beta: O=5, M=8, P=11)<br>• *Description:* Implement a sales support overlay tool within Vigil that allows users to upload client site images and superimpose physical product models (fences, gates) for visual quotes. | `@Aakash` |

________________

## 4. Debugger Device

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Debugger UI & GPS Correlation Stabilization [P2]**<br>• *Start Node:* Current debugger code and GPS coordinates parser.<br>• *End Node:* Verified GPS coordinates matching perimeter map grid in debugger logs without offset errors.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Description:* Fix GPS coordinate parsing in the debugger software to align coordinate readings with the perimeter map grid. Eliminate offset errors in GPS logs to ensure accurate physical localization. | `@Aakash` |

________________

## 5. Production Software and Tracking

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Production Barcode & Geotagger Utility Maintenance [P2]**<br>• *Start Node:* Current scanning software codebase.<br>• *End Node:* Barcode scanning integration updated for the Q2 manufacturing batch and audited.<br>• *Duration:* 4 Days (Beta: O=3, M=4, P=5)<br>• *Description:* Update and audit the scanning utility codebase to support the Q2 manufacturing batch. Maintain smooth barcode and geotag integration for production logging. | `@Krutan` |

________________

## 6. Documentations & HOTO (Handing Over - Taking Over)

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **TechDocs & Training Guides (UL/CE/FCC Compliance) [P0]**<br>• *Start Node:* Codebase architecture notes for WeldSense, Liminal Kore, and Configurator.<br>• *End Node:* Compiled system architecture guide and security profile documentation matching certification requirements.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Description:* Compile comprehensive system architecture guides, wiring diagrams, and security profiles for WeldSense, Liminal Kore, and Configurator to meet certification requirements. | `@Niraj` |
| **WeldSense 7-Stage Handover & TPS Sign-off [P0]**<br>• *Start Node:* Handover template, completed guides, and test sheets.<br>• *End Node:* Completed 7 stages (Testing, Documentation, Tutorials, Training, Assessment, Handover, TPS Acknowledgment).<br>• *Duration:* 7 Days (Beta: O=5, M=7, P=9)<br>• *Description:* Guide the WeldSense system through the formal 7-stage HOTO process. Deliver tutorials, training sessions, assessments, and obtain signed acknowledgment from the TPS team. | `@Niraj` |

________________

## 7. Learnings
Subject-specific topics assigned to owners for individual professional development.

| Topics | Subject | Owner |
| :--- | :--- | :--- |
| **Advanced Modbus Protocol** | Deep dive into Modbus RTU & TCP registers, parity, noise resilience, and simulation testing. | `@Krutan` |
| **Vulnerability Assessment & Pen Testing** | OWASP Top 10 for embedded systems, secure MQTT configurations, and network penetration workflows. | `@Niraj` |
| **High Performance Media Rendering** | WebSDK, RTSP, and low-latency web stream rendering and canvas optimization. | `@Aakash` |
