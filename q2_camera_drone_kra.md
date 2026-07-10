# Q2 2026 Camera, Drone & Product Visualization Key Result Areas (KRAs) & Tasks

This document details the Key Result Areas (KRAs) and specific mapped tasks for the **Camera, Drone, and Product Visualization** features during Q2 2026. The goals focus on resolving PTZ preset saving bugs, optimizing the web rendering pipeline for low-latency video streaming, and building interactive sales-support product overlay layouts.

---

## 1. Sanjan Camera Preset Bug Resolution [P1]

* **Owner:** `@Aakash`  
* **Duration:** 3 Days (Beta: O=2, M=3, P=4)  
* **Description:** Fix the defect preventing camera presets from saving and recalling on Sanjan cameras. Validate that preset positions are correctly stored in the database and tour routing functions without errors.

### SMART KRA Definition

| Dimension | Sanjan Camera Preset Bug Resolution KRA |
| :--- | :--- |
| **Specific** | Fix database saving and driver-level communication layers that prevent presets from being saved or recalled on Sanjan cameras. |
| **Measurable** | 100% accuracy in saving and triggering Sanjan camera presets; zero failures on continuous camera tour sweeps. |
| **Achievable** | Correct SQL transaction parameters and adjust command strings sent to the Sanjan camera API wrapper. |
| **Relevant** | Restores critical PTZ automated tour behaviors that move cameras toward triggered zones. |
| **Time-Bound** | Investigate, resolve, and run preset test cycles within 3 days. |

### Mapped Tasks
- [ ] **#395: 5. Camera Preset Not Saved on Sanjan Camera**  
  * **Summary:** Investigate preset configuration failures and database write drops on Sanjan-connected hardware.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **Sanjan Driver Command Audit**  
  * **Summary:** Audit raw PTZ command structures and preset API calls for the Sanjan camera integration.
- [ ] **Tour Sweep Verification**  
  * **Summary:** Create validation logs proving tour sweep sequences correctly recall preset coordinates without drift.

---

## 2. Vigil Lag Optimization (Ahmed KSA Client Support) [P1]

* **Owner:** `@Aakash`  
* **Duration:** Deployed under Vigil General Tasks  
* **Description:** Optimize the video and event rendering pipeline in Vigil to address sluggishness reported by the client. Target and resolve rendering bottlenecks to stabilize the web console frame rate above 30 FPS.

### SMART KRA Definition

| Dimension | Vigil Lag Optimization KRA |
| :--- | :--- |
| **Specific** | Refactor the video player and rendering scripts inside the Vigil web UI to eliminate lagging and sluggish console updates under active load. |
| **Measurable** | Maintain console UI rendering frame rate above 30 FPS under multi-stream RTSP loading on client machines. |
| **Achievable** | Optimize Canvas rendering elements, optimize stream buffering constraints, and reduce DOM recalculation overhead. |
| **Relevant** | Resolves high-priority customer complaints regarding sluggish UI performance in active KSA control rooms. |
| **Time-Bound** | Deliver profiling diagnostics and optimize client rendering code within scheduled Q2 sprints. |

### Mapped Tasks
- [ ] **#330: Get information on issue reported by Ahmed (KSA) on lagging Vigil**  
  * **Summary:** Gather client hardware details, network latency data, and diagnostic browser logs to pinpoint lag root causes.  
  * **Status:** New | **Assignee:** Krishna Patel
- [ ] **RTSP Player Buffering Optimization**  
  * **Summary:** Fine-tune video stream player buffering sizes and decoder rendering targets to reduce memory overhead.
- [ ] **Canvas and UI Refresh Optimization**  
  * **Summary:** Throttling overlay graphics updates and reducing redraw cycles on the main interactive map.

---

## 3. Site Image Overlay Tool [P1]

* **Owner:** `@Aakash`  
* **Duration:** 8 Days (Beta: O=5, M=8, P=11)  
* **Description:** Implement a sales support overlay tool within Vigil that allows users to upload client site images and superimpose physical product models (fences, gates) for visual quotes.

### SMART KRA Definition

| Dimension | Site Image Overlay Tool KRA |
| :--- | :--- |
| **Specific** | Develop an overlay tool in the Vigil interface allowing sales reps to upload customer site photos and position product overlays. |
| **Measurable** | Successful upload and placement of visual security assets; visual estimates can be saved or printed directly. |
| **Achievable** | Write HTML5 Canvas visual overlay functions using drag, scale, and rotate event listeners. |
| **Relevant** | Provides a valuable sales-enablement tool for generating visual quotes directly within the Vigil dashboard. |
| **Time-Bound** | Complete UI layout, canvas editing code, and asset library integration within 8 days. |

### Mapped Tasks
- [ ] **Visual Quote UI Upload Component**  
  * **Summary:** Add an image file upload area allowing users to import JPEG/PNG site layouts to the console.
- [ ] **Canvas Overlay Manipulation Engine**  
  * **Summary:** Write the front-end code to support drag-and-drop, resizing, and rotation of superimposed product models on the base image.
- [ ] **Product Model PNG Library Assembly**  
  * **Summary:** Gather and compress high-quality transparent PNGs representing different fence types, gates, and post options.
