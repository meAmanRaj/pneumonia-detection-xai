#!/usr/bin/env python3
import re

md_path = '/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/Bennett_University_Team25_Pneumonia_Detection_Project_Report.md'
with open(md_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Replace Fig 2 code box
fig2_old_pattern = r'```\s*\+-----------------------------------------------------------------------------------------\+\s*\|                           END-TO-END METHODOLOGY PIPELINE.*?```'
fig2_new = '<div align="center">\n\n![Figure 2: Proposed Methodology Pipeline](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig2_methodology.png)\n\n*Figure 2: Proposed Methodology: Multi-Stage Diagnostic, Visual Explainability, and Clinical Decision Pipeline.*\n\n</div>'
text = re.sub(fig2_old_pattern, lambda m: fig2_new, text, flags=re.DOTALL)

# Replace Fig 3 code box
fig3_old_pattern = r'```\s*\+-----------------------------------------------------------------------------------------\+\s*\|                           PROJECT GANTT TIMELINE.*?```'
fig3_new = '<div align="center">\n\n![Figure 3: Project Timeline (Gantt Chart)](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig3_gantt_chart.png)\n\n*Figure 3: Project Timeline (Gantt Chart): 12-Week Agile Iteration Schedule across Three 4-Week Iterations.*\n\n</div>'
text = re.sub(fig3_old_pattern, lambda m: fig3_new, text, flags=re.DOTALL)

# Locate start of 8.3 and end of 8.3.7 (start of 9. USER INTERFACE)
idx_start = text.find('### <u>8.3. Design Diagrams / UML Workflows</u>')
if idx_start == -1:
    idx_start = text.find('8.3. Design')
    idx_start = text.rfind('<div align="center">', 0, idx_start)

idx_end = text.find('## <u>9. USER INTERFACE</u>')
idx_end = text.rfind('<div align="center">', 0, idx_end)

sec83_new = """<div align="center">

### <u>8.3. Design diagrams/ UML diagrams/ Flow Charts/ E-R diagrams</u>

</div>

This section presents the structural and behavioral models that act as the engineering blueprint for the pneumonia detection and explainability system. The design encompasses product backlog requirements, layered architectural partitioning, actor use-case interactions, object-oriented class structures, end-to-end activity workflows, runtime interaction sequences, and in-memory data schemas. Together, these models ensure technical rigor, high clinical responsiveness, and strict adherence to healthcare privacy mandates.

<div align="center">

#### 8.3.1. Product Backlog Items

</div>

All features, services, and functionalities are defined as Product Backlog Items (PBIs). When features are selected from the PBIs to be developed in an iteration of 4 weeks, they are formalized as Sprint Backlog Items (SBIs) comprising user stories, measurable acceptance criteria, and technical tasks:

- **US1 (Rapid Screening):** As an attending radiologist, I want to upload a frontal chest radiograph and receive an automated pneumonia probability score within 1.5 seconds so that I can rapidly prioritize critical emergency cases.
- **US2 (Visual Saliency):** As a clinician, I want to view a Grad-CAM saliency heatmap overlaid on the radiograph so that I can visually verify whether the model is focusing on genuine parenchymal consolidation rather than anatomical artifacts.
- **US3 (Bedside Severity Triage):** As an emergency care physician, I want an interactive CURB-65 severity calculator that evaluates patient vitals and recommends outpatient versus ICU triage so that hospitalization decisions are evidence-based.
- **US4 (Targeted Therapeutics):** As a treating physician, I want pathogen-specific guidance distinguishing bacterial from viral pneumonia regimens alongside pulmonary care guidelines so that appropriate antimicrobial therapy is administered.
- **US5 (Clinical Documentation):** As a hospital administrator, I want to export an official signed PDF clinical report embedding patient metadata, original CXRs, and Grad-CAM overlays so that diagnostic findings can be archived into electronic medical records (EMR).

<div align="center">

#### 8.3.2. Architecture Diagram

</div>

The system adopts a decoupled, multi-tier architectural pattern consisting of a Presentation Tier, an Application Orchestration Tier, an AI Inference Tier, and an In-Memory Data Tier. This separation of concerns ensures that computationally intensive deep learning forward passes and gradient backpropagation are strictly isolated from user interface rendering. Consequently, the Streamlit client maintains instantaneous sub-second UI reactivity without thread-blocking stalls, while models can be dynamically reloaded or swapped (e.g., DenseNet121 vs. Custom CNN). Furthermore, handling all patient tensors statelessly in memory guarantees HIPAA privacy compliance by eliminating unencrypted disk caching. Figure 4 illustrates the component tiers and inter-layer communication protocols.

<div align="center">

![Figure 4: System Architecture Diagram](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig4_architecture.png)

*Figure 4: Architecture Diagram: Multi-Tier Framework across Presentation, Orchestration, AI Engine, and In-Memory Data Tiers.*

</div>

<div align="center">

#### 8.3.3. Use Case Diagram

</div>

The Use Case diagram defines the interactions between external clinical actors and the core functionalities of the pneumonia screening suite. Attending radiologists configure threshold parameters, inspect Grad-CAM evidence, and sign reports; emergency physicians evaluate CURB-65 triage and antibiotic protocols; and triage nurses handle initial image ingestion and demographics logging. Figure 5 depicts the system boundary and actor use case associations.

<div align="center">

![Figure 5: UML Use Case Diagram](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig5_use_case.png)

*Figure 5: Use Case Diagram: Actor Interactions across Radiologists, Emergency Physicians, and Triage Nurses.*

</div>

<div align="center">

#### 8.3.4. Class Diagram

</div>

The Class Diagram illustrates the object-oriented structure of the analytical backend and presentation layers. Key classes include `ChestXRayClassifier` for image preprocessing, `GradCAMExplainer` for gradient backpropagation and thermal colormap blending, `ThoracicRadiomics` for lateral lung masking, `CURB65Calculator` for BTS/ATS prognostic scoring, and `ReportLabGenerator` for signed diagnostic PDF export. Figure 6 details class attributes, methods, and structural associations.

<div align="center">

![Figure 6: System Class Diagram](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig6_class_diagram.png)

*Figure 6: System Class Diagram: Object-Oriented Domain Entities, Attributes, Methods, and Associations.*

</div>

<div align="center">

#### 8.3.5. Activity Diagram

</div>

The Activity Diagram models the dynamic end-to-end workflow of the screening system, from initial radiograph upload to clinical report distribution. The workflow executes preprocessing and lateral lung masking, performs deep convolutional inference, calculates Grad-CAM activation gradients, evaluates the diagnostic threshold decision diamond, and transitions into etiology guidance, CURB-65 severity scoring, and PDF generation. Figure 7 models this sequential flow.

<div align="center">

![Figure 7: Main System Activity Workflow](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig7_activity_diagram.png)

*Figure 7: Main System Activity Workflow: Sequential Data Processing from Radiograph Ingestion to Diagnostic Report Export.*

</div>

<div align="center">

#### 8.3.6. Sequence Diagram

</div>

The Sequence Diagram models the temporal message exchange between system components during an acute emergency triage scenario. The sequence traces synchronous interactions between the Clinician, Streamlit Presentation Controller, Neural Inference Engine, and ReportLab PDF Compiler, illustrating non-blocking execution and sub-second diagnostic delivery. Figure 8 delineates the temporal sequence.

<div align="center">

![Figure 8: Sequence Diagram](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig8_sequence_diagram.png)

*Figure 8: Sequence Diagram: Temporal Component Interactions for Diagnostic Inference, Heatmap Visualization, and PDF Export.*

</div>

<div align="center">

#### 8.3.7. Data Architecture

</div>

The data architecture is designed to guarantee high-throughput, sub-second screening while adhering strictly to HIPAA and patient privacy mandates. Rather than persisting unencrypted health information to disk or external databases, the system employs an entirely in-memory dataflow model using NumPy tensor buffers and Python dictionary payloads. Data entities comprise Patient Demographics, Radiographic Tensors, Saliency Matrices, CURB-65 Vital Signs, and Generated PDF Streams. Figure 9 depicts the data architecture entity relationships.

<div align="center">

![Figure 9: System Data Architecture](/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/fig9_data_architecture.png)

*Figure 9: System Data Architecture: In-Memory Entity Relationships and Stateless Privacy-Preserving Dataflow Pipeline.*

</div>

---

"""

text = text[:idx_start] + sec83_new + text[idx_end:]

# Replace Chapter 10 code boxes using lambda
c10_old_pattern = r'```\s*ALGORITHM ComputeGradCAMHeatmap.*?```'
c10_1_new = """1. **INITIALIZE** GradientModel GM extracting activations A of layer L_name and predictions Y.
2. **WITH** GradientTape as tape:
   - *a.* **FORWARD** pass: (A, Y) = GM(X)
   - *b.* **IDENTIFY** class logit y_c for Pneumonia category.
3. **COMPUTE** gradients: G = tape.gradient(y_c, A).
4. **COMPUTE** importance weights alpha_k via Global Average Pooling.
5. **COMPUTE** weighted combination: L_cam = SUM_k (alpha_k * A^k).
6. **APPLY** Rectified Linear Unit (ReLU): L_cam = MAX(0, L_cam).
7. **NORMALIZE** heatmap: H = (L_cam - MIN(L_cam)) / (MAX(L_cam) - MIN(L_cam) + 1e-8).
8. **RESIZE** H to (224, 224) via bicubic interpolation.
9. **APPLY** ColorMap JET to H yielding 3-channel H_color.
10. **BLEND** images: I_overlay = alpha * H_color + (1 - alpha) * X.
11. **RETURN** (H, I_overlay)."""
text = re.sub(c10_old_pattern, lambda m: c10_1_new, text, flags=re.DOTALL)

c10_2_old_pattern = r'```\s*ALGORITHM AnalyzeThoracicRadiograph.*?```'
c10_2_new = """1. **CONVERT** img_rgb to single-channel grayscale I_gray.
2. **NORMALIZE** pixel values: I_norm = I_gray / 255.0.
3. **DEFINE** anatomical coordinate masks:
   - *Right lateral lung:* y in [0.22, 0.78], x in [0.12, 0.40]
   - *Left lateral lung:* y in [0.22, 0.78], x in [0.62, 0.88]
   - *Upper spinal bone:* y in [0.08, 0.22], x in [0.44, 0.56]
4. **COMPUTE** mean intensities: mu_right, mu_left, mu_spine.
5. **COMPUTE** lateral lung-to-bone opacity ratios: R_right = mu_right / mu_spine, R_left = mu_left / mu_spine.
6. **COMPUTE** lateral consolidation percentages (pixels > 0.50): C_right, C_left.
7. **COMPUTE** thoracic hemithorax asymmetry: Asym = |mu_left - mu_right| / MAX(mu_left, mu_right).
8. **EVALUATE** pathological threshold:
   - *IF* MAX(R_right, R_left) > 0.82 OR MAX(C_right, C_left) > 0.70: prob_boost = 0.88 + 0.10 * Asym
   - *ELSE:* prob_boost = 0.42 * (MAX(R_right, R_left) / 0.82)
9. **RETURN** FindingsDictionary(prob_boost, consolidation_index, Asym, R_max)"""
text = re.sub(c10_2_old_pattern, lambda m: c10_2_new, text, flags=re.DOTALL)

c10_3_old_pattern = r'```\s*ALGORITHM GenerateClinicalReport.*?```'
c10_3_new = """1. **EVALUATE** CURB-65 Score: score = confusion + urea + resp_rate + bp + age_65.
   - *IF* score == 0: Low Risk (< 1.5% mortality) -> Outpatient Home Care.
   - *ELIF* 1 <= score <= 2: Intermediate Risk (~ 8.0%) -> Inpatient Ward Observation.
   - *ELSE:* Severe High Risk (15%-30%) -> Urgent Hospitalization / ICU Evaluation.
2. **INITIALIZE** in-memory byte buffer: buffer = BytesIO().
3. **CONFIGURE** ReportLab SimpleDocTemplate with standard Letter dimensions and margins.
4. **BUILD** Document Flowables:
   - *a.* Draw Bennett Health System clinic letterhead and emergency banner.
   - *b.* Format Patient Demographics Table (Name, MRN, Age, Gender, Referring Physician).
   - *c.* Format AI Quantitative Findings Table (Probability, Lobe Focus, Consolidation %).
   - *d.* Embed side-by-side Flowable Images: Original CXR and Grad-CAM Saliency Overlay.
   - *e.* Append CURB-65 Severity Triage Banner with color-coded mortality risk.
   - *f.* Append Pathogen-Specific Antimicrobial Protocol and Pulmonary Care Guidelines.
   - *g.* Insert Radiologist Verification Sign-off Box and Medicolegal CAD Disclaimer.
5. **COMPILE** document: doc.build(flowables).
6. **RETURN** buffer.getvalue()."""
text = re.sub(c10_3_old_pattern, lambda m: c10_3_new, text, flags=re.DOTALL)

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Markdown file successfully updated with clean diagrams and algorithms!')
