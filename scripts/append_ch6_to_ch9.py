#!/usr/bin/env python3
"""
Append Chapters 6 to 9 to build_full_document_content.py
"""

content = '''
# =========================================================================
# CHAPTER 6: PROJECT PLANNING
# =========================================================================
b.append(h(1, "6. PROJECT PLANNING", page_break=True))
b.append(p(
    "Effective execution of a multidisciplinary biomedical machine learning project necessitates structured lifecycle management, "
    "disciplined stakeholder coordination, and rigorous technical setup. This chapter details our project governance and resource planning.",
    space_after=140
))

# 6.1 Project Lifecycle
b.append(h(2, "6.1. Project Lifecycle"))
b.append(p(
    "The team adopted an Agile/Scrum engineering framework organized into four 3-week iterations (Sprints). Agile was selected for its adaptability "
    "in addressing deep learning convergence challenges and incorporating ongoing clinical usability feedback. Figure 3 illustrates the Gantt timeline.",
    space_after=140
))
gantt_diagram = [
    "+-----------------------------------------------------------------------------------------+",
    "|                           PROJECT GANTT TIMELINE (12 WEEKS)                             |",
    "+-----------------------------------------------------------------------------------------+",
    "| Sprint 1 (Wk 1-3) : Dataset Curation, 85/15 Stratified Split, Custom CNN Baseline       |",
    "|                     [████████████]                                                      |",
    "| Sprint 2 (Wk 4-6) : DenseNet121 Transfer Learning, Grad-CAM Backpropagation Engine      |",
    "|                                   [████████████]                                        |",
    "| Sprint 3 (Wk 7-9) : Lateral Radiomics, CURB-65 Triage, Streamlit 4-Tab Web Architecture|",
    "|                                                 [████████████]                          |",
    "| Sprint 4 (Wk 10-12): ReportLab PDF Generator, Clinical Evaluation, Final Capstone Report|",
    "|                                                               [████████████]            |",
    "+-----------------------------------------------------------------------------------------+"
]
b.append(code_box(gantt_diagram))
b.append(cap("Figure", 3, "Project Timeline (Gantt Chart): 12-Week Agile Iteration Schedule across Four Sprints"))

# 6.2 Project Setup
b.append(h(2, "6.2. Project Setup"))
b.append(cap("Table", 8, "Project Setup Decisions"))
t8_headers = ["#", "Decision Category", "Technical Choice & Justification"]
t8_rows = [
    ["1", "Primary Technical Stack", "Python 3.12, TensorFlow 2.16 / Keras 3 for deep learning; OpenCV 4.x for image manipulation; Streamlit 1.32 for clinical UI; ReportLab 4.1 for PDF generation."],
    ["2", "Backbone Architecture", "DenseNet121 with ImageNet pre-training for maximum feature reuse and high sensitivity; Custom 4-stage CNN for benchmarking."],
    ["3", "Explainability (XAI) Framework", "Gradient-weighted Class Activation Mapping (Grad-CAM) targeting final convolutional layer with JET thermal colormapping."],
    ["4", "Coding & Documentation Standards", "PEP 8 compliance, Google docstring format, type annotations, and automated test scripts."],
    ["5", "Version Control & Collaboration", "Git with local branch isolation; semantic commit messaging; tracking commit hash cfd4c38."],
    ["6", "Clinical Decision Rules", "British Thoracic Society (BTS) / American Thoracic Society (ATS) CURB-65 criteria."],
    ["7", "Data Privacy & HIPAA Compliance", "100% client-side memory processing; no persistent external database storage of patient identifiable health data."]
]
b.append(tbl(t8_headers, t8_rows, [600, 2400, 6360]))

# 6.3 Stakeholders
b.append(h(2, "6.3. Stakeholders"))
b.append(cap("Table", 9, "Project Stakeholders"))
t9_headers = ["Stakeholder", "Role and Responsibilities"]
t9_rows = [
    ["Sarthak Mishra", "Project Mentor: Technical oversight, deep learning architecture review, evaluation guidance."],
    ["Dr. Abhay Bansal", "Dean, SCSET: Academic governance, resource facilitation, project milestone validation."],
    ["Aman Raj (E23CSEU0928)", "Team Lead & ML Engineer: CNN modeling, DenseNet121 fine-tuning, Grad-CAM mathematics, radiomic algorithm design."],
    ["Raaghav Sharma (E23CSEU0914)", "Full-Stack & Clinical UI Developer: Streamlit dashboard, ReportLab PDF engine, CURB-65 triage logic, documentation."],
    ["Attending Radiologists", "Primary End Users: Rapid triaging, secondary validation of consolidation zones via Grad-CAM."],
    ["Emergency Care Physicians", "Secondary End Users: Utilizing CURB-65 triage score and antibiotic regimens for acute admissions."],
    ["Patients & Healthcare System", "Beneficiaries: Reduced diagnostic delays, lower misdiagnosis rates, improved survival outcomes."]
]
b.append(tbl(t9_headers, t9_rows, [2800, 6560]))

# 6.4 Project Resources
b.append(h(2, "6.4. Project Resources"))
b.append(cap("Table", 10, "Project Resources"))
t10_headers = ["Resource Category", "Resource Description", "Quantity / Specification"]
t10_rows = [
    ["Capstone Team", "Undergraduate student engineers (ML Engineer, UI/Backend Developer)", "2 Members"],
    ["Academic Mentor", "Faculty mentorship and research guidance", "1 Mentor"],
    ["Local Compute", "Apple MacBook Air (M-series, 16 GB Unified Memory, Metal acceleration)", "1 Workstation"],
    ["Cloud Training Compute", "Google Colab GPU Instance (NVIDIA Tesla T4, 16 GB VRAM)", "Cloud Runtime"],
    ["Benchmark Dataset", "Kermany Pediatric Chest Radiograph Cohort (5,863 JPEG images)", "1.15 GB Dataset"],
    ["Software Toolchain", "VS Code, Git, Python 3.12 Virtualenv, Streamlit, ReportLab", "Open-Source / Free"]
]
b.append(tbl(t10_headers, t10_rows, [2400, 4760, 2200]))

# 6.5 Assumptions
b.append(h(2, "6.5. Assumptions"))
b.append(cap("Table", 11, "Project Assumptions"))
t11_headers = ["#", "Assumption Statement"]
t11_rows = [
    ["A1", "Weekly sprint reviews with mentor Sarthak Mishra remain consistent throughout the semester."],
    ["A2", "The Kermany benchmark dataset maintains ground-truth radiological diagnostic integrity."],
    ["A3", "Client workstations support modern HTML5 web browsers (Chrome, Safari, Firefox) for Streamlit UI rendering."],
    ["A4", "Emergency clinical staff possess basic familiarity with CURB-65 parameters (confusion, urea, respiratory rate, blood pressure, age)."]
]
b.append(tbl(t11_headers, t11_rows, [600, 8760]))

# =========================================================================
# CHAPTER 7: PROJECT TRACKING
# =========================================================================
b.append(h(1, "7. PROJECT TRACKING", page_break=True))
b.append(p(
    "To ensure schedule compliance and high code quality, our team maintained rigorous tracking, version control, and multi-channel communication protocols.",
    space_after=140
))

# 7.1 Tracking
b.append(h(2, "7.1. Tracking"))
b.append(cap("Table", 12, "Tracking"))
t12_headers = ["Tracking Domain", "Mechanism & Platform Description", "Tracking Artifact / Location"]
t12_rows = [
    ["Source Code", "Modular Git repository with decoupled src/, models/, reports/, notebooks/ directories.", "Local repo commit cfd4c38."],
    ["Bug & Issue Tracking", "Sprint task board and issue backlog tracking error fixes (TensorBoard, cv2 import, dark mode).", "Project Sprint Log."],
    ["Project Documents", "Standardized Miniproject Proposal, Architecture Guide, and Bennett University Template Report.", "reports/ directory."],
    ["Model Versioning", "Checkpoints saved in Keras native format (.keras) with epoch-wise metric logs.", "models/ directory."],
    ["Testing & Validation", "Automated import smoke tests, synthetic CXR test generators, and unit test suites.", "src/evaluate.py & app.py."]
]
b.append(tbl(t12_headers, t12_rows, [2200, 4760, 2400]))

# 7.2 Communication Plan
b.append(h(2, "7.2. Communication Plan"))
b.append(cap("Table", 13, "Regularly Scheduled Meetings"))
t13_headers = ["Meeting Type", "Frequency / Schedule", "Attendees", "Primary Agenda"]
t13_rows = [
    ["Mentor Sync-up", "Weekly (Thursdays)", "Team & Mentor Sarthak Mishra", "Sprint review, blocker resolution, model performance critique."],
    ["Internal Standup", "Twice Weekly", "Aman Raj & Raaghav Sharma", "Task assignment, code review, merge conflict prevention."],
    ["Classroom Lab Review", "Weekly Lab Sessions", "Team & SCSET Faculty", "Rubric compliance, milestone verification, demonstration tests."],
    ["Sprint Planning", "Every 3 Weeks", "Aman Raj & Raaghav Sharma", "PBI backlog prioritization and SBI sprint goal definition."]
]
b.append(tbl(t13_headers, t13_rows, [2000, 2000, 2400, 2960]))

b.append(cap("Table", 14, "Information To Be Shared Within Our Group"))
t14_headers = ["Information Type", "Sharing Frequency", "Communication Channel"]
t14_rows = [
    ["Git Commits & Feature Branches", "Daily upon push", "Git log & Developer chat."],
    ["Validation Metric Deviations", "Post-training runs", "Jupyter Notebook & TensorBoard logs."],
    ["UI & Layout Enhancements", "Real-time during testing", "Streamlit hot-reloads & Slack/WhatsApp."]
]
b.append(tbl(t14_headers, t14_rows, [2800, 2600, 3960]))

b.append(cap("Table", 15, "Information To Be Provided To Other Groups"))
t15_headers = ["Recipient", "Information Delivered", "Delivery Channel", "Timeline"]
t15_rows = [
    ["Mentor / Evaluators", "Bi-weekly sprint progress reports", "Email & University LMS", "Every Sprint End"],
    ["Academic Department", "Final Capstone Report & Presentation", "Official PDF submission", "November 2026"],
    ["Clinical Evaluators", "Live interactive demonstration & video", "Live browser demo", "Final Evaluation"]
]
b.append(tbl(t15_headers, t15_rows, [2000, 3200, 2400, 1760]))

# 7.3 Deliverables
b.append(h(2, "7.3. Deliverables"))
b.append(cap("Table", 16, "Project Deliverables"))
t16_headers = ["#", "Deliverable Item", "Format & Description"]
t16_rows = [
    ["1", "Feasibility Study & Requirements Specification", "Academic report assessing technical, clinical, and operational viability."],
    ["2", "Complete Modular Python Source Code", "Fully documented codebase (src/models.py, src/gradcam.py, src/utils.py, src/report_generator.py, app.py)."],
    ["3", "Google Colab GPU Training Notebook", "Self-contained notebook (pneumonia_detection_colab.ipynb) for end-to-end cloud training."],
    ["4", "Interactive Streamlit Web Dashboard", "Production-ready 4-tab clinical suite with dynamic threshold tuning and Grad-CAM visualization."],
    ["5", "Clinical Diagnostic PDF Report Engine", "ReportLab 4.x automated compiler generating official signed medical reports."],
    ["6", "Final Project Report & Live Demonstration", "Comprehensive Bennett University SCSET formatted document and live demonstration."]
]
b.append(tbl(t16_headers, t16_rows, [600, 3400, 5360]))

# =========================================================================
# CHAPTER 8: SYSTEM ANALYSIS AND DESIGN
# =========================================================================
b.append(h(1, "8. INTRODUCTION TO SYSTEM ANALYSIS AND DESIGN", page_break=True))
b.append(p(
    "This chapter presents the architectural foundation, object-oriented design, behavioral models, and dynamic interaction sequences of the platform.",
    space_after=140
))

# 8.1 Overall Description
b.append(h(2, "8.1. Overall Description"))
b.append(p(
    "The system operates as an interactive, multi-tiered clinical application. Frontal radiographs enter the pipeline through an in-memory ingestion interface. "
    "The image is dispatched simultaneously to the DenseNet121 neural classifier and the lateral thoracic radiomic analyzer. Upon classification, the class score "
    "is backpropagated into the final convolutional layer to generate Grad-CAM heatmaps. All findings flow into the 4-tab clinical suite, where practitioners can "
    "review visual evidence, review treatment protocols, compute CURB-65 risk scores, and trigger instant PDF generation in under 2 seconds.", space_after=160
))

# 8.2 Users and Roles
b.append(h(2, "8.2. Users and Roles"))
b.append(cap("Table", 17, "System Users and Roles"))
t17_headers = ["User Role", "Operational Responsibilities & Interactions"]
t17_rows = [
    ["Attending Radiologist", "Uploads frontal CXR, adjusts diagnostic threshold (0.10–0.90), inspects Grad-CAM heatmaps to verify consolidation, reviews radiomic indices, and signs official diagnostic PDF report."],
    ["Emergency Care Physician", "Inputs bedside vital signs into CURB-65 calculator, reviews bacterial vs. viral antibiotic protocols, and determines outpatient vs. inpatient triage."],
    ["Triage Nurse", "Performs initial CXR upload, enters patient demographic information (Name, MRN, Age, Gender), and records baseline vitals."],
    ["System Developer / Admin", "Maintains model checkpoints, updates clinical guidelines, monitors inference latency, and manages dependencies."]
]
b.append(tbl(t17_headers, t17_rows, [2400, 6960]))

# 8.3 Design Diagrams
b.append(h(2, "8.3. Design Diagrams, UML Diagrams, and Workflows"))

# 8.3.1 Product Backlog Items
b.append(h(3, "8.3.1. Product Backlog Items"))
b.append(bullet("US1: As an attending radiologist, I want to upload a frontal chest X-ray and receive a pneumonia probability score within 2 seconds so that I can quickly triage critical cases."))
b.append(bullet("US2: As a clinician, I want to view a Grad-CAM thermal heatmap overlaid on the patient's radiograph so that I can visually verify whether the AI is detecting genuine consolidation."))
b.append(bullet("US3: As an emergency physician, I want an interactive CURB-65 calculator that takes patient vitals and automatically recommends outpatient vs. inpatient care so that admission decisions are evidence-based."))
b.append(bullet("US4: As a physician, I want etiology-specific treatment guidelines distinguishing bacterial from viral pneumonia so that I do not inappropriately prescribe antibiotics."))
b.append(bullet("US5: As a medical records administrator, I want to export a finalized clinical PDF report embedding patient details, CXRs, and Grad-CAM overlays so that it can be archived in the patient EMR."))

# 8.3.2 Architecture Diagram
b.append(h(3, "8.3.2. Architecture Diagram"))
arch_diagram = [
    "+-----------------------------------------------------------------------------------------+",
    "|                           MULTI-TIER SYSTEM ARCHITECTURE                                |",
    "+-----------------------------------------------------------------------------------------+",
    "| [CLIENT TIER]       Streamlit Interactive Web Browser Interface                         |",
    "|                     Sidebar Tuning | Saliency Tab | Treatment Tab | CURB-65 | PDF Export|",
    "|                                                ^                                        |",
    "|                                                | REST / In-Memory Python IPC            |",
    "|                                                v                                        |",
    "| [APPLICATION TIER]  app.py (Controller & Presentation Orchestrator)                     |",
    "|                     ├── Clinical Threshold Evaluator                                    |",
    "|                     └── ReportLab PDF Dispatcher                                        |",
    "|                                                ^                                        |",
    "|                                                | Function Calls                         |",
    "|                                                v                                        |",
    "| [ANALYTICAL ENGINE] src/                                                                |",
    "|                     ├── models.py     : DenseNet121 & Custom 4-Stage CNN                |",
    "|                     ├── gradcam.py    : Mathematical Gradient Backpropagation Engine    |",
    "|                     ├── utils.py      : Lateral Thoracic Radiomics & Heart Masking      |",
    "|                     └── report_generator.py : ReportLab 4.x Medical Document Builder    |",
    "|                                                ^                                        |",
    "|                                                | I/O                                    |",
    "|                                                v                                        |",
    "| [DATA & STORAGE]    Kermany Dataset (5,863 CXRs) | Keras Models (.keras) | Sample PDFs  |",
    "+-----------------------------------------------------------------------------------------+"
]
b.append(code_box(arch_diagram))
b.append(cap("Figure", 4, "System Architecture Diagram: Decoupled Multi-Tier Clinical Screening Framework"))

# 8.3.3 Use Case Diagram
b.append(h(3, "8.3.3. Use Case Diagram"))
uc_diagram = [
    "+-----------------------------------------------------------------------------------------+",
    "|                                   USE CASE DIAGRAM                                      |",
    "+-----------------------------------------------------------------------------------------+",
    "|  (Radiologist)                                                   (Emergency Doctor)     |",
    "|        |                                                                 |              |",
    "|        +---> [UC1: Upload Chest X-Ray Radiograph]                        |              |",
    "|        +---> [UC2: Adjust Diagnostic Sensitivity Threshold]              |              |",
    "|        +---> [UC3: Inspect Grad-CAM Thermal Saliency Map] <--------------+              |",
    "|        +---> [UC4: Evaluate Lateral Consolidation & Asymmetry]           |              |",
    "|        |                                                                 |              |",
    "|        |     [UC5: Input Patient Vital Signs (CURB-65)] <----------------+              |",
    "|        |     [UC6: Review Pathogen Treatment Guidelines] <---------------+              |",
    "|        |                                                                 |              |",
    "|        +---> [UC7: Compile & Download Official PDF Medical Report] <-----+              |",
    "+-----------------------------------------------------------------------------------------+"
]
b.append(code_box(uc_diagram))
b.append(cap("Figure", 5, "Use Case Diagram: Actor Interactions across Radiologist and Emergency Physician Roles"))

# 8.3.4 Class Diagram
b.append(h(3, "8.3.4. Class Diagram"))
class_diagram = [
    "+-----------------------------------+        +-----------------------------------+",
    "|           DenseNetModel           |        |         GradCAMVisualizer         |",
    "+-----------------------------------+        +-----------------------------------+",
    "| - model: tf.keras.Model           |        | - last_conv_layer: str            |",
    "| - input_shape: (224, 224, 3)      |        | - colormap: int (cv2.COLORMAP)    |",
    "+-----------------------------------+        +-----------------------------------+",
    "| + predict_pneumonia(img): float   |        | + compute_heatmap(img, model): arr|",
    "| + get_last_conv_layer(): Layer    |        | + overlay_heatmap(img, map, alpha)|",
    "+-----------------------------------+        +-----------------------------------+",
    "                  ^                                            ^                  ",
    "                  |                                            |                  ",
    "                  +--------------------+-----------------------+                  ",
    "                                       |                                          ",
    "+-----------------------------------+  |     +-----------------------------------+",
    "|         RadiomicAnalyzer          |  |     |          ReportGenerator          |",
    "+-----------------------------------+  |     +-----------------------------------+",
    "| - lateral_masks: tuple            |  |     | - patient_metadata: dict          |",
    "+-----------------------------------+  |     | - diagnostic_payload: dict        |",
    "| + analyze_thoracic_ratio(img): dict  |     +-----------------------------------+",
    "| + compute_consolidation_index(img)|  |     | + generate_clinical_pdf(): bytes  |",
    "+-----------------------------------+  |     | + draw_header_and_signature(): void|",
    "                                       |     +-----------------------------------+",
    "                                       v                                          ",
    "                     +-----------------------------------+                        ",
    "                     |         CURB65Calculator          |                        ",
    "                     +-----------------------------------+                        ",
    "                     | - confusion: bool, urea: bool     |                        ",
    "                     | - resp_rate: bool, bp: bool, age:b|                        ",
    "                     +-----------------------------------+                        ",
    "                     | + calculate_score(): int          |                        ",
    "                     | + get_triage_recommendation(): str|                        ",
    "                     +-----------------------------------+                        "
]
b.append(code_box(class_diagram))
b.append(cap("Figure", 6, "System Class Diagram: Object-Oriented Architecture of the Analytical and Clinical Modules"))

# 8.3.5 Activity Diagram
b.append(h(3, "8.3.5. Activity Diagram"))
activity_diagram = [
    "(Start) -> [Upload Radiograph] -> [Resize to 224x224 & Normalize] -> [Execute Dual Engine]",
    "                                                                               |",
    "  +----------------------------------------------------------------------------+",
    "  |                                                                            |",
    "  v                                                                            v",
    "[DenseNet121 Inference]                                          [Lateral Radiomic Masking]",
    "  |                                                                            |",
    "  v                                                                            v",
    "[P(Pneumonia) Probability]                                       [Consolidation % & Asymmetry]",
    "  |                                                                            |",
    "  +-------------------------------------+--------------------------------------+",
    "                                        |",
    "                                        v",
    "                       [Compute Grad-CAM Activation Gradients]",
    "                                        |",
    "                                        v",
    "                       [Apply ReLU & Blend Thermal Heatmap Overlay]",
    "                                        |",
    "                                        v",
    "              <Is P(Pneumonia) >= Threshold (e.g. 0.45)?>",
    "                     /                                   \\",
    "             [YES]  /                                     \\  [NO]",
    "                   v                                       v",
    "        [Alert: PNEUMONIA DETECTED]               [Alert: NORMAL (CLEAR LUNGS)]",
    "        [Render Tabs: Saliency, Treatment,        [Render Clear Guidance & Triage]",
    "         CURB-65, PDF Generator]                                 |",
    "                   |                                             |",
    "                   +--------------------+------------------------+",
    "                                        |",
    "                                        v",
    "                         [Download Official Clinical PDF Report] -> (End)"
]
b.append(code_box(activity_diagram))
b.append(cap("Figure", 7, "Main System Activity Workflow: Sequential Data Processing from Upload to Diagnostic Report"))

# 8.3.6 Sequence Diagram
b.append(h(3, "8.3.6. Sequence Diagram"))
sequence_diagram = [
    "User (Clinician)       Streamlit (UI)        DenseNet/GradCAM         ReportLab Engine",
    "       |                     |                      |                        |",
    "       |--- 1. Upload CXR -->|                      |                        |",
    "       |                     |--- 2. Forward img -->|                        |",
    "       |                     |                      |-- 3. Forward Pass ---->|",
    "       |                     |                      |<- 4. Prob + Gradients -|",
    "       |                     |<-- 5. Return Score --|                        |",
    "       |                     |    & Saliency Map    |                        |",
    "       |<- 6. Display UI ----|                      |                        |",
    "       |   Tabs & Heatmaps   |                      |                        |",
    "       |                     |                      |                        |",
    "       |-- 7. Enter Vitals ->|                      |                        |",
    "       |   & Click Download  |                      |                        |",
    "       |                     |--- 8. Request PDF Compilation --------------->|",
    "       |                     |    (Patient Info + Embed CXR/Heatmaps)        |",
    "       |                     |<-- 9. Return PDF Binary Stream ---------------|",
    "       |<- 10. Deliver PDF --|                      |                        |"
]
b.append(code_box(sequence_diagram))
b.append(cap("Figure", 8, "Sequence Diagram: Step-by-Step Component Interactions for Diagnostic Inference and PDF Export"))

# 8.3.7 Data Architecture
b.append(h(3, "8.3.7. Data Architecture"))
b.append(p(
    "Data entities are handled in memory to guarantee HIPAA compliance. Radiographs are represented as NumPy arrays of shape (224, 224, 3) with float32 values. "
    "Heatmaps are stored as single-channel float32 matrices before conversion into 8-bit unsigned integer RGB colormaps. The PDF compiler receives an immutable dictionary "
    "payload containing patient demographics, probability scores, radiomic metrics, CURB-65 triage outcomes, and Pillow image handles.", space_after=160
))

# =========================================================================
# CHAPTER 9: USER INTERFACE
# =========================================================================
b.append(h(1, "9. USER INTERFACE", page_break=True))
b.append(p(
    "The clinical user interface is engineered using Streamlit, featuring an intuitive, high-contrast, theme-adaptive design optimized for clinical workstations.",
    space_after=140
))

# 9.1 UI Description
b.append(h(2, "9.1. UI Description"))
b.append(p(
    "The UI is divided into two primary sections: (1) A persistent Left Sidebar providing real-time control over model selection (DenseNet121 vs. Custom CNN), "
    "clinical diagnostic threshold slider (0.10–0.90), Grad-CAM heatmap opacity alpha slider (0.10–1.00), colormap selector (JET, Viridis, Plasma, Magma), "
    "and published benchmark performance metrics; and (2) A Main Clinical Workspace organized into four cohesive tabs: "
    "Tab 1 (Saliency & Heatmap Localization) displaying quantitative metrics and a 3-column comparative view (Original CXR, Saliency Heatmap, Superimposed Overlay); "
    "Tab 2 (Treatment & Care Protocol) detailing bacterial vs. viral pharmacology, pulmonary physical therapy, and red-flag emergency criteria; "
    "Tab 3 (Clinical Severity CURB-65) with interactive 5-point checkbox triage; and Tab 4 (Export Official PDF Report) offering customizable patient metadata and a one-click PDF download button.",
    space_after=160
))

# 9.2 UI Mockup
b.append(h(2, "9.2. UI Mockup"))
b.append(p(
    "Figure 10 presents the live interface demonstrating the Saliency & Heatmap localization tab alongside the sidebar diagnostic controls on a confirmed pneumonia radiograph.",
    space_after=120
))

# Insert Tab 1 Screenshot
b.append(img_drawing("rId21", 5486400, 3268293, 21, "Fig10A", "Tab 1 Saliency & Heatmap"))
b.append(cap("Figure", 10, "User Interface Mockup: (Top) Diagnostic Badge & Quantitative Radiomics; (Bottom) 3-Column Grad-CAM Evidence Localization"))

# Insert Sidebar Screenshot
b.append(img_drawing("rId22", 1828800, 6689622, 22, "Fig10B", "Sidebar Settings"))
b.append(cap("Figure", 11, "User Interface Mockup: Left Sidebar Diagnostic Tuning, Architecture Selection, and Benchmark Metrics"))

print("Chapters 6 to 9 appended.")
'''

with open("/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/scripts/build_full_document_content.py", "a") as f:
    f.write(content)

print("Appended Chapters 6-9 to builder.")
