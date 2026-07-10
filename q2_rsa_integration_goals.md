## 1. Genetec Integration

SMART goal draft for Point 3: Genetec Integration across **Liminal-K**, **FenSense**, and **WeldSense**.

**Owner:** `@Aakash`  
**Work Package:** Genetec WebSDK VMS Integration & Certification Prep [P0]  
**Duration:** 12 Days (Beta: O=8, M=11, P=20)

### Product Integration Scope


| Product       | Key Vigil Events Mapped to Genetec                                                  | Integration Focus                                                               |
| ------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| **Liminal-K** | Kore alarms, sensor intrusion, PTZ actions, relay board status, zone events         | Kore-to-Genetec alarm mapping, acknowledge/reset sync, event subscription       |
| **FenSense**  | Fence intrusion, cut detection, device connectivity, MQTT alarm states              | Intrusion-to-Genetec alarm trigger, alarm recovery sync, notification alignment |
| **WeldSense** | Wire-level cut, intrusion threshold breach, tilt/voltage/temperature critical state | Per-wire cut-to-Genetec alarm mapping, configurable threshold event triggers    |


### SMART Goal: Genetec WebSDK Integration


| Area           | Goal                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Specific**   | Build a Genetec Security Center integration using the official WebSDK so Vigil can connect securely for **Liminal-K**, **FenSense**, and **WeldSense** deployments, read Genetec alarm/event state, trigger Genetec alarms from product-specific Vigil events, and synchronize acknowledge/reset actions where required.                                                                                                                       |
| **Measurable** | The integration should support authenticated connection, connection health visibility, alarm listing, alarm trigger, alarm acknowledge, alarm reset/investigation flow where supported, event subscription, and structured logs for every integration action across all three products. At least the core alarm lifecycle for Liminal-K, FenSense, and WeldSense events should be validated in a lab or customer-approved Genetec environment. |
| **Achievable** | Use the existing Vigil VMS/Genetec manager, WebSDK service layer, MQTT action flow, Liminal Kore/Sensor event handling, FenSense alarm flows, WeldSense cut/intrusion handling, and manager lifecycle patterns. Initial scope should focus on alarm operations and live event sync per product before expanding into advanced diagnostics.                                                                                                     |
| **Relevant**   | This allows Liminal-K, FenSense, and WeldSense deployments to work with Genetec-based security sites without replacing the customer's VMS workflow. It improves operator response by keeping product device events and Genetec alarm workflows aligned.                                                                                                                                                                                        |
| **Time-Bound** | Deliver in phases: WebSDK connection and health first, per-product alarm operations second (Liminal-K → FenSense → WeldSense), event streaming and Vigil mapping third, then final testing, documentation, tutorials, training, assessment, and TPS handover before release approval.                                                                                                                                                          |


### Rating Note

In the overall Vigil product rating table, Genetec Integration is required only for **Vigil Rating 3** and **Vigil Rating 4**.

The table below uses **Genetec-specific ratings**. These ratings describe how complete the Genetec integration is:


| Genetec Rating | Meaning                                                                                                               |
| -------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Rating 1**   | Basic WebSDK connectivity and configuration are available for the product.                                            |
| **Rating 2**   | Core alarm operations for the product are available and usable from Vigil backend flows.                              |
| **Rating 3**   | Event sync, mapping, logs, and operational behavior for the product are ready for validation.                         |
| **Rating 4**   | Production hardening, operator visibility, reliability, documentation, and TPS handover are complete for the product. |


### Detailed Table View


| Sr. No | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Genetec Rating 1 | Genetec Rating 2 | Genetec Rating 3 | Genetec Rating 4 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | ---------------- | ---------------- | ---------------- |
| 1      | **Liminal-K — Genetec WebSDK Integration:** Use the Vigil VMS/Genetec manager and WebSDK service layer to connect Liminal-K deployments to **Genetec Security Center** with authenticated WebSDK credentials and application identity. Map Kore alarms, sensor intrusion, relay board critical state, and zone events to **Genetec alarm entities**. Support Genetec alarm listing, trigger Genetec alarm on Liminal-K events via MQTT action flow, Genetec acknowledge/reset/investigation sync, and continuous Genetec event subscription. Validate on **Genetec Security Desk** with live stream and camera trigger tests on Kore/sensor event injection. | Yes              | Yes              | Yes              | Yes              |
| 2      | **FenSense — Genetec WebSDK Integration:** Integrate FenSense fence intrusion, cut detection, device connectivity loss, and MQTT alarm states with **Genetec Security Center** through the official WebSDK. Trigger mapped **Genetec alarms** on intrusion/cut events, synchronize Genetec acknowledge/reset with FenSense alarm recovery after sensor restore, and subscribe to Genetec events without blocking Vigil backend flows. Expose Genetec connection health, session/retry status, and structured WebSDK action logs. Certified in lab or customer-approved Genetec environment with Security Desk operator workflow validation.                  |                  | Yes              | Yes              | Yes              |
| 3      | **WeldSense — Genetec WebSDK Integration:** Map WeldSense per-wire cut, intrusion threshold breach, and critical tilt/voltage/temperature events to **Genetec alarm entities** via WebSDK using configurable wire-level naming rules and missing-mapping behavior. Trigger Genetec alarms on physical/simulated cut under channel redundancy, sync acknowledge/reset between Vigil and Genetec Security Desk, and stream Genetec events for mapped weld-zone entities. Secure WebSDK tokens/credentials server-side, handle expired session and network drop gracefully, and complete Genetec certification prep with documentation and TPS handover.        |                  |                  | Yes              | Yes              |


### Goal Statement

By the release milestone, Vigil should provide a reliable Genetec WebSDK integration for **Liminal-K**, **FenSense**, and **WeldSense** where authorized deployments can connect to Genetec Security Center, trigger mapped Genetec alarms from product-specific Vigil events, receive relevant Genetec event updates, and synchronize acknowledge/reset workflows where required.

The integration should be secure, observable, tested against a lab or approved Genetec environment per product, documented for TPS/deployment teams, and accepted through the full 7-stage development process before release.

---

## 2. Milestone Integration

SMART goal draft for Point 6: Milestone 2025/26 Integration across **Liminal-K**, **FenSense**, and **WeldSense**.

**Owner:** `@Krutan`  
**Work Package:** Milestone XProtect Integration & Certification Prep [P0]  
**Duration:** 14 Days (Beta: O=10, M=13, P=22)

### Product Integration Scope


| Product       | Key Vigil Events Mapped to Milestone                                                | Integration Focus                                                                |
| ------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Liminal-K** | Kore alarms, sensor intrusion, PTZ actions, relay board status, zone events         | Kore-to-XProtect alarm mapping, acknowledge/reset sync, event streaming          |
| **FenSense**  | Fence intrusion, cut detection, device connectivity, MQTT alarm states              | Intrusion-to-XProtect alarm trigger, alarm recovery sync, notification alignment |
| **WeldSense** | Wire-level cut, intrusion threshold breach, tilt/voltage/temperature critical state | Per-wire cut-to-XProtect alarm mapping, configurable threshold event triggers    |


### SMART Goal: Milestone XProtect Integration


| Area           | Goal                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Specific**   | Build a Milestone XProtect integration using the official Client SDK so Vigil can connect securely for **Liminal-K**, **FenSense**, and **WeldSense** deployments, read Milestone alarm/event state, trigger Milestone alarms from product-specific Vigil events, and synchronize acknowledge/reset actions where required. Method to be explored and approved by `@niraj-ar` in consultation with TPS.                                          |
| **Measurable** | The integration should support authenticated connection, connection health visibility, alarm listing, alarm trigger, alarm acknowledge, alarm reset/investigation flow where supported, event subscription, and structured logs for every integration action across all three products. At least the core alarm lifecycle for Liminal-K, FenSense, and WeldSense events should be validated in a lab or customer-approved Milestone environment. |
| **Achievable** | Use the existing Milestone SDK configuration, C++ wrapper, Vigil VMS manager lifecycle patterns, MQTT action flow, and product-specific event handling (Liminal Kore/Sensor, FenSense alarms, WeldSense cut/intrusion). Initial scope should focus on alarm operations and live event sync per product before expanding into advanced diagnostics.                                                                                               |
| **Relevant**   | This allows Liminal-K, FenSense, and WeldSense deployments to work with Milestone-based security sites without replacing the customer's VMS workflow. It improves operator response by keeping product device events and Milestone alarm workflows aligned.                                                                                                                                                                                      |
| **Time-Bound** | Deliver in phases: XProtect SDK connection and health first, per-product alarm operations second (Liminal-K → FenSense → WeldSense), event streaming and Vigil mapping third, 2025/26 method approval, then final testing, documentation, tutorials, training, assessment, and TPS handover before release approval.                                                                                                                             |


### Rating Note

In the overall Vigil product rating table, Milestone 2025/26 Integration is required for **Vigil Rating 4**.

The table below uses **Milestone-specific ratings**. These ratings describe how complete the Milestone integration is:


| Milestone Rating | Meaning                                                                                                                                        |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rating 1**     | Basic XProtect SDK connectivity and configuration are available for the product.                                                               |
| **Rating 2**     | Core alarm operations for the product are available and usable from Vigil backend flows.                                                       |
| **Rating 3**     | Event sync, mapping, logs, and operational behavior for the product are ready for validation.                                                  |
| **Rating 4**     | Production hardening, operator visibility, reliability, documentation, TPS handover, and 2025/26 method approval are complete for the product. |


### Detailed Table View


| Sr. No | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Milestone Rating 1 | Milestone Rating 2 | Milestone Rating 3 | Milestone Rating 4 |
| ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ------------------ | ------------------ | ------------------ |
| 1      | **Liminal-K — Milestone XProtect Integration:** Use the existing **XProtect Client SDK** configuration and C++ wrapper (issues #298, #361) to connect Liminal-K deployments to Milestone XProtect. Map Kore alarms, sensor intrusion, relay board status, and zone events to **XProtect alarm entities**. Support XProtect alarm listing, trigger, acknowledge/reset sync, and live event streaming from the Milestone VMS manager. Deliver validated integration package passing the **XProtect Client SDK certification test checklist**. Milestone **2025/26 integration method** explored and approved by `@niraj-ar` in consultation with TPS. | Yes                | Yes                | Yes                | Yes                |
| 2      | **FenSense — Milestone XProtect Integration:** Integrate FenSense intrusion, cut, and MQTT alarm recovery flows with **Milestone XProtect** via Client SDK. Trigger mapped XProtect alarms on fence breach, synchronize XProtect alarm clear when FenSense sensor restores, and maintain stable event streaming during normal site activity with SDK reconnect after network interruption. Resolve integration defects aligned with FenSense alarm sticky-state behavior. Complete XProtect certification checklist validation and operator visibility for Milestone connection status from Vigil.                                                  |                    | Yes                | Yes                | Yes                |
| 3      | **WeldSense — Milestone XProtect Integration:** Map WeldSense per-wire cut, intrusion threshold breach, and critical tilt/voltage/temperature state to **XProtect alarm entities** through the Client SDK wrapper with configurable wire-level mapping rules. Validate redundant cut simulation event injection into XProtect, structured SDK action logs, secure credential handling, and performance/reliability under normal weld-site activity. Pass **XProtect certification test checklist**, complete 7-stage development process, and obtain Milestone **2025/26 method approval** from `@niraj-ar` with TPS before release.                |                    |                    | Yes                | Yes                |


### Goal Statement

By the release milestone, Vigil should provide a reliable Milestone XProtect integration for **Liminal-K**, **FenSense**, and **WeldSense** where authorized deployments can connect to Milestone XProtect, trigger mapped Milestone alarms from product-specific Vigil events, receive relevant Milestone event updates, and synchronize acknowledge/reset workflows where required.

The integration method for Milestone 2025/26 should be explored and approved by `@niraj-ar` in consultation with TPS. The integration should be secure, observable, tested against a lab or approved Milestone environment per product, documented for TPS/deployment teams, and accepted through the full 7-stage development process before release.

---

## 3. Feature Rating Criteria — Table View

Ratings represent progressive maturity levels for product capabilities. **Yes** indicates the criterion is met at that rating level.


| Rating Level | Definition                                                                     |
| ------------ | ------------------------------------------------------------------------------ |
| **1**        | Initial implementation — core functionality present                            |
| **2**        | Stabilized — bugs addressed, basic usability validated                         |
| **3**        | Feature complete — R&D approved, pending final validation                      |
| **4**        | Production ready — TPS/usability validated, certification or handover eligible |



| Sr. No | Description                                                                                                                                                                                                                                                        | 1   | 2   | 3   | 4   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | --- | --- | --- |
| 1      | **WeldSense Icon & Config:** Aesthetic, rotatable icon for individual wire-level cut detection. Includes adjustable thresholds (intrusion/cut), real-time text displays (tilt, voltage, temperature, thresholds). Functionality approved by R&D, usability by TPS. | Yes | Yes | Yes | Yes |
| 2      | **Vigil LK Feature Parity:** Includes filterable logs (Kore, sensor, PTZ, Relay Board), visual historical data, floating camera views, role-based Kore property details, and zone views.                                                                           | Yes | Yes | Yes | Yes |
| 3      | **Genetec Integration:** Capabilities built via webSDK for Liminal-K, FenSense, and WeldSense.                                                                                                                                                                     |     |     | Yes | Yes |
| 4      | **Multilingual Support:** Validated by regional experts (English/Hindi by TPS, Arabic by KSA SPOC).                                                                                                                                                                |     |     | Yes | Yes |
| 5      | **Native Notification System:** User-selectable parameters for Vigil status and sensor (intrusion) alarms.                                                                                                                                                         |     |     | Yes | Yes |
| 6      | **Milestone 2025/26 Integration:** Method explored and approved by `@niraj-ar` in consultation with TPS for Liminal-K, FenSense, and WeldSense.                                                                                                                    |     |     |     | Yes |
| 7      | **User-Defined Triggers:** Uses inputs (Alarms, temp, RB digital inputs, connection statuses) to execute outputs (PTZ control, Audio alarms).                                                                                                                      |     |     |     | Yes |
| 8      | **Audio Alarms (TTS):** Secure, user-defined text converted into audio and saved as system alarms (internet-connected, vulnerability-free).                                                                                                                        |     |     |     | Yes |
| 9      | **7-Stage Development Process:** Delivered features pass testing, documentation, tutorials, training, assessment, and TPS handover acknowledgement.                                                                                                                |     |     |     |     |


