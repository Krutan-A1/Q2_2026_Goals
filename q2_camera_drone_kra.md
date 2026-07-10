# Q2 2026 Camera, Drone & Product Visualization Key Result Areas (KRAs) & Tasks

This document outlines the Key Result Areas (KRAs) and detailed task breakdowns for the **Camera, Drone, and Product Visualization** features in Q2 2026. The focus is entirely on outcomes and deliverables rather than the engineering effort.

---

## 1. Sanjan Camera Preset Bug Resolution [P1]

* **Owner:** `@Aakash`  
* **Duration:** 3 Days  
* **Outcome-Oriented KRA:** Restore functional saving/recalling of camera presets on Sanjan cameras, enabling automated camera tours without routing failures.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #395: Fix Sanjan Camera Preset Database Write Defect**  
    *   *Explanation:* A database write error drops coordinate payloads when saving presets for Sanjan cameras. This task requires updating the SQL transaction query code to verify that preset coordinates are fully written to the database before returning a success code.
*   **[ ] Audit Sanjan PTZ Driver Command Mappings**  
    *   *Explanation:* Stale commands in the driver API cause drift in camera movements. The developer must audit and update PTZ driver command strings to align with the camera firmware specifications.
*   **[ ] Verify Camera Tour Sweeps**  
    *   *Explanation:* Operators need automated tours to sweep across critical zones. This task requires writing validation scripts to run continuous tour sweeps on test cameras, confirming that coordinates remain accurate after multiple cycles.

---

## 2. Vigil Lag Optimization (Ahmed KSA Client Support) [P1]

* **Owner:** `@Aakash`  
* **Duration:** Deployed under Vigil General Tasks  
* **Outcome-Oriented KRA:** Stabilize Vigil console UI frame rate above 30 FPS under multi-stream RTSP loading, eliminating UI sluggishness for the KSA client.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #330: Client Lag Diagnostics & Support**  
    *   *Explanation:* The KSA client reports slow UI response times when running multiple video feeds. This task requires analyzing client system specifications, network latency, and browser logs to identify rendering bottlenecks.
*   **[ ] RTSP Player Buffering Configurations**  
    *   *Explanation:* Large player buffer sizes cause video lag on lower-spec machines. This task involves optimizing video stream player settings and tuning buffer sizes to reduce memory overhead.
*   **[ ] Optimize Canvas Rendering Redraw Cycles**  
    *   *Explanation:* The browser redraws the interactive map too often, causing sluggishness during events. The developer must implement throttling mechanisms to only redraw map elements when coordinate changes exceed a set threshold.

---

## 3. Site Image Overlay Tool [P1]

* **Owner:** `@Aakash`  
* **Duration:** 8 Days  
* **Outcome-Oriented KRA:** Deliver a sales-team utility within Vigil to overlay physical product models on client site images with drag/scale capabilities.

### Mapped Tasks (Detailed Explanations)

*   **[ ] Build Client Site Image Upload Component**  
    *   *Explanation:* Sales reps need to upload photos of client sites directly into Vigil. This task requires building a secure file upload drag-and-drop area that accepts JPEG/PNG files and formats them for the layout designer.
*   **[ ] Write Drag-and-Drop Canvas Manipulation Script**  
    *   *Explanation:* Users need to position overlay models on site photos. This task requires writing frontend event listeners to support dragging, scaling, and rotating product models on top of uploaded site images.
*   **[ ] Compile PNG Product Model Library**  
    *   *Explanation:* The tool requires clean, transparent images of products (fences, gates, posts) for overlays. This task involves gathering, transparent-cropping, and compressing these PNG assets.
