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
| **Genetec WebSDK VMS Integration & Certification Prep [P0]**<br>• *Start Node:* Genetec WebSDK documentation, API keys, and existing SDK draft.<br>• *End Node:* Live stream connection on Genetec Security Desk and successful camera trigger tests on event injection.<br>• *Duration:* 12 Days (Beta: O=8, M=11, P=20)<br>• *Outcome KRA:* Deliver a certified Genetec Security Center WebSDK integration for Liminal-K, FenSense, and WeldSense, supporting bidirectional alarm syncing, authentication, and live streaming on Genetec Security Desk. | `@Aakash` |
| **Milestone XProtect Integration & Certification Prep [P0]**<br>• *Start Node:* Milestone SDK configuration, existing C++ wrapper, and issue #298 / #361 details.<br>• *End Node:* Validated Milestone integration package and passing test checklist for XProtect Client SDK.<br>• *Duration:* 14 Days (Beta: O=10, M=13, P=22)<br>• *Outcome KRA:* Deliver a certified Milestone XProtect integration package utilizing the C++ SDK wrapper that supports stable event streaming, alarm mapping, and automatic connection recovery. | `@Krutan` |

________________

## 3. Vigil
Covers main codebase enhancements, bug fixing, and stabilization for WeldSense, Liminal K, and FenSense.

### A. WeldSense (Epic #141 Follow-up)
*All tasks focus on stabilizing current Q1 releases (Rating 2 to 4) and fixing critical regressions.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **WeldSense Code Stabilization & UI Feature Parity [P0]**<br>• *Start Node:* Current WeldSense UI and configurator code.<br>• *End Node:* Feature parity release with FenSense/Liminal-K, including WeldSense Icon, audio alarms, and notifications.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Outcome KRA:* Achieve 100% UI feature parity between WeldSense and Liminal-K/FenSense, including rotatable icons, custom IP config, and Arm Zone controls in Vigil. | `@Aakash` |
| **Triggers Bug Remediation & Duplicate Prevention [P0]**<br>• *Start Node:* Issues #388, #390, #391.<br>• *End Node:* Code merged with trigger verification logic that validates and rejects double events.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Outcome KRA:* Deliver validation logic that prevents duplicate sensor trigger configurations, eliminating double event alerts in Vigil. | `@Niraj` |
| **WeldSense UI/UX Defect Resolution [P1]**<br>• *Start Node:* Issues #349, #383, #387.<br>• *End Node:* Properties UI panel rendering historical and live KP values correctly; locator returns directly to map viewport.<br>• *Duration:* 8 Days (Beta: O=5, M=8, P=11)<br>• *Outcome KRA:* Deliver a fully functional WeldSense properties panel showing accurate live/historical KP graphs and direct map locator navigation. | `@Aakash` |
| **Redundant Setup Physical Testing & Cut Simulation [P0]**<br>• *Start Node:* Redundant hardware setup in office and issues #199, #202.<br>• *End Node:* Completed test log sheets showing 100% detection rate on simulated cuts under channel redundancy.<br>• *Duration:* 7 Days (Beta: O=4, M=7, P=10)<br>• *Outcome KRA:* Validate 100% detection rate on physical WeldSense redundant channel failovers, verified via cut simulation and signed test sheets. | `@Krutan` |

### B. Camera & Drone
*Focuses on fixing integration defects on active systems.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Sanjan Camera Preset Bug Resolution [P1]**<br>• *Start Node:* Issue #395 (presets failing to save/recall on Sanjan camera).<br>• *End Node:* Preset verification logs showing correct database storage and successful camera tour routing.<br>• *Duration:* 3 Days (Beta: O=2, M=3, P=4)<br>• *Outcome KRA:* Restore functional saving/recalling of camera presets on Sanjan cameras, enabling automated camera tours without routing failures. | `@Aakash` |
| **Vigil Lag Optimization (Ahmed KSA Client Support) [P1]**<br>• *Start Node:* Issue #330 (lag and UI sluggishness reports from Ahmed).<br>• *End Node:* Render pipeline optimizations completed with web console frame rate stabilized above 30 FPS.<br>• *Outcome KRA:* Stabilize Vigil console UI frame rate above 30 FPS under multi-stream RTSP loading, eliminating UI sluggishness for the KSA client. | `@Aakash` |

### C. Liminal K
*Focuses on log storage stability, hardware indicators, and SIM access.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Hardware Alarm Indicators & Audio Disconnect Fixes [P0]**<br>• *Start Node:* Issues #403, #404 (missing chain cut/disconnect indicators when connected to Kore).<br>• *End Node:* Audio alarms and disconnect icons triggering accurately in direct connection mode.<br>• *Duration:* 4 Days (Beta: O=2, M=4, P=6)<br>• *Outcome KRA:* Deliver accurate chain cut/disconnect alerts and visual indicators on Vigil when sensors are directly connected to Liminal Kore. | `@Aakash` |
| **Relay Control IO Operations UI Redesign [P1]**<br>• *Start Node:* Issue #402 (restoring older layout usability).<br>• *End Node:* High-efficiency grid layout approved and deployed for the 6-Relay panel.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Outcome KRA:* Deploy an updated 6-relay control UI grid that synchronizes relay ON/OFF states over MQTT with zero delay. | `@Aakash` |
| **Logger Schema Standardization & UI Export [P1]**<br>• *Start Node:* Issues #348, #384, #405, #406, #407, #408 (loading indicators, multiple filters, time synchronization, export).<br>• *End Node:* Unified logging format in SQL schema with UI export functions and robust filtering.<br>• *Duration:* 9 Days (Beta: O=6, M=9, P=12)<br>• *Outcome KRA:* Deliver a unified SQL logging database schema with loading states, multi-level filters, and CSV/XLSX export functions in the UI. | `@Krutan` |
| **Liminal Kore Log Memory Leak Remediation [P0]**<br>• *Start Node:* Issue #430 (database growth causing controller hangs).<br>• *End Node:* Deployed log database compression and automated pruning cron script; memory usage monitored stable under 70%.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Outcome KRA:* Stabilize Liminal Kore memory usage below 70% under continuous operations through automated database pruning cron tasks. | `@Krutan` |
| **Vigil Access via IoT SIM Connectivity [P1]**<br>• *Start Node:* India region IoT SIM configurations and cellular modem specifications.<br>• *End Node:* Successful remote connection testing over cellular network using secure VPN/port tunnel.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Outcome KRA:* Establish secure remote connection tunnels to Vigil over cellular IoT SIM networks for the India region. | `@Niraj` |
| **Virtual Modbus Communication Simulator [P1]**<br>• *Start Node:* Modbus register maps for LK, WeldSense, and FenSense.<br>• *End Node:* Deployed standalone UI utility over RS485 channel allowing engineers to simulate sensor data packets.<br>• *Duration:* 11 Days (Beta: O=8, M=11, P=14)<br>• *Outcome KRA:* Deliver a functional RS485 Modbus RTU/TCP register simulator utility allowing SIs to verify sensor communication on PLC systems. | `@Krutan` |

### D. FenSense
*Focuses on security, stability, and alarm recovery bugs.*

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **MQTT Credentials & Port Hardening (VAPT Remediation) [P0]**<br>• *Start Node:* Issues #522, #524 (MQTT credentials conflict and port configuration bugs).<br>• *End Node:* Mosquitto config secured with unique client credentials; default ports modified and audited.<br>• *Duration:* 5 Days (Beta: O=3, M=5, P=7)<br>• *Outcome KRA:* Achieve VAPT compliance for MQTT brokers by deploying unique client credentials and secure customized port configurations. | `@Niraj` |
| **Alarm Recovery Sticky States & Notification Stacking [P0]**<br>• *Start Node:* Issues #496, #515, #516 (alarms remaining active after recovery; UI overlays distorted).<br>• *End Node:* Automated alarm clear logic running upon sensor restore; popups stack cleanly in z-index.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Outcome KRA:* Resolve stuck alarms after sensor recovery and ensure multiple intrusion popups stack cleanly in z-index without visual overlap. | `@Aakash` |

### E. Central Database
| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **FenSense & WeldSense Central Database Setup [P1]**<br>• *Start Node:* Multi-device schema and warranty/license tracking requirements.<br>• *End Node:* Central DB service indexing and consolidating distributed logs, warranty information, and licenses.<br>• *Duration:* 12 Days (Beta: O=8, M=12, P=16)<br>• *Outcome KRA:* Deliver a central database service indexing distributed logs, licensing, and warranty tracking across FenSense and WeldSense devices. | `@Niraj` |

### F. Product Visualization
| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Site Image Overlay Tool [P1]**<br>• *Start Node:* Product visual library and client site images.<br>• *End Node:* Integrated sales-team tool inside Vigil allowing visual superimposition of products (fences/gates) on client site images.<br>• *Duration:* 8 Days (Beta: O=5, M=8, P=11)<br>• *Outcome KRA:* Deliver a sales-team utility within Vigil to overlay physical product models on client site images with drag/scale capabilities. | `@Aakash` |

________________

## 4. Debugger Device

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Debugger UI & GPS Correlation Stabilization [P2]**<br>• *Start Node:* Current debugger code and GPS coordinates parser.<br>• *End Node:* Verified GPS coordinates matching perimeter map grid in debugger logs without offset errors.<br>• *Duration:* 6 Days (Beta: O=4, M=6, P=8)<br>• *Outcome KRA:* Align debugger logs and perimeter grid coordinates to eliminate GPS offset errors on tracking maps. | `@Aakash` |

________________

## 5. Production Software and Tracking

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **Production Barcode & Geotagger Utility Maintenance [P2]**<br>• *Start Node:* Current scanning software codebase.<br>• *End Node:* Barcode scanning integration updated for the Q2 manufacturing batch and audited.<br>• *Duration:* 4 Days (Beta: O=3, M=4, P=5)<br>• *Outcome KRA:* Update and audit manufacturing tracking utilities to support barcode scanning and geotagging for the Q2 product batch. | `@Krutan` |

________________

## 6. Documentations & HOTO (Handing Over - Taking Over)

| Key Result (Work Package Details) | Owner |
| :--- | :--- |
| **TechDocs & Training Guides (UL/CE/FCC Compliance) [P0]**<br>• *Start Node:* Codebase architecture notes for WeldSense, Liminal Kore, and Configurator.<br>• *End Node:* Compiled system architecture guide and security profile documentation matching certification requirements.<br>• *Duration:* 10 Days (Beta: O=7, M=10, P=13)<br>• *Outcome KRA:* Compile certified system architecture guides, wiring diagrams, and security profiles matching UL/CE/FCC compliance. | `@Niraj` |
| **WeldSense 7-Stage Handover & TPS Sign-off [P0]**<br>• *Start Node:* Handover template, completed guides, and test sheets.<br>• *End Node:* Completed 7 stages (Testing, Documentation, Tutorials, Training, Assessment, Handover, TPS Acknowledgment).<br>• *Duration:* 7 Days (Beta: O=5, M=7, P=9)<br>• *Outcome KRA:* Secure written TPS sign-off for WeldSense handover by executing the formal 7-stage PMP training and assessment process. | `@Niraj` |

________________

## 7. Learnings
Subject-specific topics assigned to owners for individual professional development.

| Topics | Subject | Owner |
| :--- | :--- | :--- |
| **Advanced Modbus Protocol** | Deep dive into Modbus RTU & TCP registers, parity, noise resilience, and simulation testing. | `@Krutan` |
| **Vulnerability Assessment & Pen Testing** | OWASP Top 10 for embedded systems, secure MQTT configurations, and network penetration workflows. | `@Niraj` |
| **High Performance Media Rendering** | WebSDK, RTSP, and low-latency web stream rendering and canvas optimization. | `@Aakash` |
