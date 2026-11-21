#!/usr/bin/env python3
"""
Generate publication-quality diagram PNG images for the Bennett University Project Report:
- Figure 2: Methodology Pipeline Diagram
- Figure 3: Project Gantt Chart (12-Week Agile Timeline)
- Figure 4: Multi-Tier System Architecture Diagram
- Figure 5: UML Use Case Diagram
- Figure 6: UML Class Diagram
- Figure 7: Main System Activity Diagram
- Figure 8: UML Sequence Diagram
- Figure 9: System Data Architecture Diagram
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/figures"
ARTIFACT_DIR = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------------------------------------------------------------
# Figure 2: Methodology Pipeline Diagram
# -----------------------------------------------------------------------------
def make_fig2():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')
    
    stages = [
        ("Stage 1: Ingestion & Prep", ["Frontal Radiograph", "224x224x3 Bicubic", "Stratified 85/15 Split"], "#DBEAFE", "#1E40AF"),
        ("Stage 2: Dual Core AI", ["DenseNet121 Backbone", "Radiomic Lung Masking", "Cardiac Suppression"], "#E0E7FF", "#3730A3"),
        ("Stage 3: Saliency XAI", ["Grad-CAM conv5 layer", "ReLU Filtered Gradients", "JET Thermal Overlay"], "#FEF3C7", "#92400E"),
        ("Stage 4: Clinical Triage", ["Diagnostic Threshold", "CURB-65 Severity (0-5)", "Etiology Guidelines"], "#DCFCE7", "#166534"),
        ("Stage 5: Delivery Suite", ["Streamlit 4-Tab UI", "ReportLab PDF Engine", "Physician Sign-Off"], "#FCE7F3", "#9D174D")
    ]
    
    box_w = 1.6
    box_h = 3.6
    y_pos = 0.7
    
    for i, (title, items, bg_color, border_color) in enumerate(stages):
        x_pos = 0.3 + i * 1.95
        # Background box
        rect = patches.FancyBboxPatch((x_pos, y_pos), box_w, box_h, boxstyle="round,pad=0.1",
                                     fc=bg_color, ec=border_color, lw=2)
        ax.add_patch(rect)
        # Title banner
        ax.text(x_pos + box_w/2, y_pos + box_h - 0.4, title, fontsize=9.5, fontweight='bold',
                color=border_color, ha='center', va='center')
        # Separator line
        ax.plot([x_pos + 0.1, x_pos + box_w - 0.1], [y_pos + box_h - 0.7, y_pos + box_h - 0.7],
                color=border_color, lw=1)
        # Item bullets
        for j, item in enumerate(items):
            ax.text(x_pos + 0.15, y_pos + box_h - 1.2 - j * 0.7, f"• {item}", fontsize=8.2,
                    color="#1F2937", ha='left', va='top', wrap=True)
            
        # Arrow to next stage
        if i < len(stages) - 1:
            ax.annotate('', xy=(x_pos + box_w + 0.35, y_pos + box_h/2),
                        xytext=(x_pos + box_w, y_pos + box_h/2),
                        arrowprops=dict(facecolor='#4B5563', edgecolor='#4B5563', arrowstyle="->", lw=2))
            
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig2_methodology.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig2_methodology.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 2")

# -----------------------------------------------------------------------------
# Figure 3: Gantt Timeline
# -----------------------------------------------------------------------------
def make_fig3():
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.5, 3.5)
    
    tasks = [
        ("Iteration 3: Clinical Suite, CURB-65 & PDF Report", 8, 12, "#10B981", "#065F46"),
        ("Iteration 2: DenseNet121, Grad-CAM & Radiomics", 4, 8, "#3B82F6", "#1E40AF"),
        ("Iteration 1: Data Curation, Augmentation & Baseline CNN", 0, 4, "#F59E0B", "#B45309")
    ]
    
    y_positions = [2.2, 1.2, 0.2]
    
    for (label, start, end, fill, border), y in zip(tasks, y_positions):
        rect = patches.FancyBboxPatch((start, y - 0.3), end - start, 0.6,
                                     boxstyle="round,pad=0.05", fc=fill, ec=border, lw=1.5)
        ax.add_patch(rect)
        ax.text(start + (end-start)/2, y, label, ha='center', va='center',
                fontsize=9, fontweight='bold', color='white')
        
    ax.set_yticks([])
    ax.set_xticks(range(0, 13))
    ax.set_xticklabels([f"Week {i}" if i % 2 == 0 or i == 12 else "" for i in range(0, 13)], fontsize=9)
    ax.set_xlabel("Project Timeline (12 Weeks)", fontsize=10, fontweight='bold', labelpad=8)
    ax.grid(axis='x', linestyle='--', alpha=0.6)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig3_gantt_chart.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig3_gantt_chart.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 3")

# -----------------------------------------------------------------------------
# Figure 4: Multi-Tier Architecture Diagram
# -----------------------------------------------------------------------------
def make_fig4():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    tiers = [
        ("Presentation Tier (Client)", 4.6, 1.0, "#DBEAFE", "#1E40AF",
         ["Streamlit Clinical UI", "Sidebar Tuning Controls", "4-Tab Workspace (Saliency, Rx, CURB-65, PDF)"]),
        ("Application Tier (Orchestration)", 3.1, 1.0, "#E0E7FF", "#3730A3",
         ["app.py Orchestrator", "Session State Manager", "Threshold & Colormap Evaluator"]),
        ("AI Inference & Analytical Tier", 1.6, 1.0, "#FEF3C7", "#92400E",
         ["DenseNet121 Transfer Backbone", "Grad-CAM Gradient Engine", "Thoracic Radiomics Filter"]),
        ("Delivery & In-Memory Data Tier", 0.1, 1.0, "#DCFCE7", "#166534",
         ["ReportLab PDF Builder", "NumPy In-Memory Buffers", "Zero-Persistence HIPAA Cache"])
    ]
    
    for title, y, h, bg, border, items in tiers:
        rect = patches.FancyBboxPatch((0.5, y), 9.0, h, boxstyle="round,pad=0.1", fc=bg, ec=border, lw=2)
        ax.add_patch(rect)
        ax.text(0.8, y + h - 0.25, title, fontsize=10, fontweight='bold', color=border)
        for idx, item in enumerate(items):
            # pill sub-box
            sub_x = 0.8 + idx * 2.85
            sub_rect = patches.FancyBboxPatch((sub_x, y + 0.15), 2.7, 0.45, boxstyle="round,pad=0.05",
                                             fc="white", ec=border, lw=1)
            ax.add_patch(sub_rect)
            ax.text(sub_x + 1.35, y + 0.37, item, fontsize=8, ha='center', va='center', color="#1F2937")
            
        # Arrow down
        if y > 0.5:
            ax.annotate('', xy=(5.0, y - 0.05), xytext=(5.0, y + 0.05),
                        arrowprops=dict(facecolor='#4B5563', edgecolor='#4B5563', arrowstyle="<->", lw=2))
            
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig4_architecture.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig4_architecture.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 4")

# -----------------------------------------------------------------------------
# Figure 5: UML Use Case Diagram
# -----------------------------------------------------------------------------
def make_fig5():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # System Boundary Box
    sys_box = patches.FancyBboxPatch((2.6, 0.4), 4.8, 5.2, boxstyle="round,pad=0.1", fc="#F8FAFC", ec="#64748B", lw=2)
    ax.add_patch(sys_box)
    ax.text(5.0, 5.3, "Pneumonia CAD & Clinical Suite System Boundary", ha='center', fontsize=10, fontweight='bold', color="#0F172A")
    
    # Use cases (ovals)
    use_cases = [
        ("UC1: Upload CXR & Run Screening", 4.4),
        ("UC2: Adjust Threshold & Alpha Opacity", 3.6),
        ("UC3: Inspect Grad-CAM Saliency Maps", 2.8),
        ("UC4: Calculate CURB-65 Severity Triage", 2.0),
        ("UC5: Review Antimicrobial Protocols", 1.2),
        ("UC6: Generate Signed Clinical PDF", 0.6)
    ]
    for text, y in use_cases:
        ellipse = patches.Ellipse((5.0, y + 0.2), 4.0, 0.55, fc="#EFF6FF", ec="#2563EB", lw=1.5)
        ax.add_patch(ellipse)
        ax.text(5.0, y + 0.2, text, ha='center', va='center', fontsize=8.5, fontweight='bold', color="#1E3A8A")
        
    # Actors
    # Radiologist (Left)
    ax.text(1.2, 4.2, "Attending\nRadiologist", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0F172A")
    ax.plot([1.2, 1.2], [3.4, 3.8], color="#0F172A", lw=2) # body
    ax.plot([0.9, 1.5], [3.6, 3.6], color="#0F172A", lw=2) # arms
    ax.plot([1.2, 0.9], [3.4, 3.0], color="#0F172A", lw=2) # legs
    ax.plot([1.2, 1.5], [3.4, 3.0], color="#0F172A", lw=2)
    circle = patches.Circle((1.2, 4.0), 0.2, fc="white", ec="#0F172A", lw=2)
    ax.add_patch(circle)
    
    # Emergency Physician (Right)
    ax.text(8.8, 2.2, "Emergency\nPhysician", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0F172A")
    ax.plot([8.8, 8.8], [1.4, 1.8], color="#0F172A", lw=2)
    ax.plot([8.5, 9.1], [1.6, 1.6], color="#0F172A", lw=2)
    ax.plot([8.8, 8.5], [1.4, 1.0], color="#0F172A", lw=2)
    ax.plot([8.8, 9.1], [1.4, 1.0], color="#0F172A", lw=2)
    circle2 = patches.Circle((8.8, 2.0), 0.2, fc="white", ec="#0F172A", lw=2)
    ax.add_patch(circle2)
    
    # Association lines
    # Radiologist to UC1, UC2, UC3, UC6
    for y in [4.6, 3.8, 3.0, 0.8]:
        ax.plot([1.5, 3.0], [3.6, y], color="#475569", lw=1.2, linestyle="-")
    # Physician to UC4, UC5, UC6
    for y in [2.2, 1.4, 0.8]:
        ax.plot([8.5, 7.0], [1.6, y], color="#475569", lw=1.2, linestyle="-")
        
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig5_use_case.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig5_use_case.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 5")

# -----------------------------------------------------------------------------
# Figure 6: UML Class Diagram
# -----------------------------------------------------------------------------
def make_fig6():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    classes = [
        ("ChestXRayClassifier", 0.5, 3.2, 2.7, 2.4, "#EFF6FF", "#1D4ED8",
         ["- weights_path: str", "- threshold: float"],
         ["+ load_model(): bool", "+ predict(img): tuple", "+ get_probability(): float"]),
        ("GradCAMExplainer", 3.6, 3.2, 2.7, 2.4, "#FEF3C7", "#B45309",
         ["- layer_name: str", "- colormap: str"],
         ["+ compute_gradients(img)", "+ generate_heatmap(): ndarray", "+ blend_overlay(alpha): img"]),
        ("ThoracicRadiomics", 6.8, 3.2, 2.7, 2.4, "#F3E8FF", "#6D28D9",
         ["- lung_masks: dict", "- bone_ratio_thr: float"],
         ["+ segment_laterals(img)", "+ calc_consolidation(): float", "+ evaluate_asymmetry(): float"]),
        ("CURB65Calculator", 1.8, 0.4, 2.9, 2.2, "#DCFCE7", "#15803D",
         ["- criteria_flags: list[bool]", "- patient_age: int"],
         ["+ evaluate_score(): int", "+ get_risk_tier(): str", "+ get_triage_guideline(): str"]),
        ("ReportLabGenerator", 5.3, 0.4, 3.2, 2.2, "#FFE4E6", "#BE123C",
         ["- template_path: str", "- metadata: dict"],
         ["+ build_patient_table()", "+ embed_radiographs(cxr, cam)", "+ export_pdf_bytes(): bytes"])
    ]
    
    for name, x, y, w, h, bg, border, attrs, methods in classes:
        # Box
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=bg, ec=border, lw=1.5)
        ax.add_patch(rect)
        # Class Header
        ax.text(x + w/2, y + h - 0.25, name, ha='center', fontsize=9, fontweight='bold', color=border)
        ax.plot([x, x + w], [y + h - 0.4, y + h - 0.4], color=border, lw=1)
        # Attributes
        curr_y = y + h - 0.65
        for attr in attrs:
            ax.text(x + 0.1, curr_y, attr, fontsize=7.5, color="#1F2937")
            curr_y -= 0.25
        ax.plot([x, x + w], [curr_y + 0.05, curr_y + 0.05], color=border, lw=1)
        curr_y -= 0.25
        # Methods
        for m in methods:
            ax.text(x + 0.1, curr_y, m, fontsize=7.5, color="#1F2937")
            curr_y -= 0.25
            
    # Connector lines
    ax.plot([3.2, 3.6], [4.4, 4.4], color="#475569", lw=1.5, linestyle="--")
    ax.plot([6.3, 6.8], [4.4, 4.4], color="#475569", lw=1.5, linestyle="--")
    ax.plot([3.2, 3.2], [3.2, 1.5], color="#475569", lw=1.5)
    ax.plot([3.2, 4.7], [1.5, 1.5], color="#475569", lw=1.5)
    ax.plot([4.7, 5.3], [1.5, 1.5], color="#475569", lw=1.5)
    
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig6_class_diagram.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig6_class_diagram.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 6")

# -----------------------------------------------------------------------------
# Figure 7: Main System Activity Diagram
# -----------------------------------------------------------------------------
def make_fig7():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Start Circle
    start = patches.Circle((1.0, 4.8), 0.2, fc="#1E293B", ec="#0F172A")
    ax.add_patch(start)
    ax.text(1.0, 5.2, "Start / CXR Intake", ha='center', fontsize=8, fontweight='bold', color="#1E293B")
    
    # Steps
    steps = [
        ("1. Ingest CXR & Normalize", 2.2, 4.5, 1.6, 0.6),
        ("2. Dual Forward Inference", 4.3, 4.5, 1.6, 0.6),
        ("3. Compute Grad-CAM", 6.4, 4.5, 1.6, 0.6),
        ("4. Blend Saliency Heatmap", 8.2, 4.5, 1.6, 0.6)
    ]
    for text, x, y, w, h in steps:
        r = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc="#EFF6FF", ec="#2563EB", lw=1.2)
        ax.add_patch(r)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color="#1E40AF")
        
    ax.annotate('', xy=(2.2, 4.8), xytext=(1.2, 4.8), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    ax.annotate('', xy=(4.3, 4.8), xytext=(3.8, 4.8), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    ax.annotate('', xy=(6.4, 4.8), xytext=(5.9, 4.8), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    ax.annotate('', xy=(8.2, 4.8), xytext=(8.0, 4.8), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    
    # Diamond Decision
    diamond = patches.Polygon([[9.0, 3.4], [9.6, 2.9], [9.0, 2.4], [8.4, 2.9]], fc="#FEF3C7", ec="#B45309", lw=1.5)
    ax.add_patch(diamond)
    ax.text(9.0, 2.9, "P(Pneumonia)\n>= Threshold?", ha='center', va='center', fontsize=7, fontweight='bold', color="#92400E")
    ax.annotate('', xy=(9.0, 3.4), xytext=(9.0, 4.5), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    
    # Branches
    # Yes (Left/Down)
    r_yes = patches.FancyBboxPatch((5.8, 2.0), 2.0, 0.7, boxstyle="round,pad=0.05", fc="#FEE2E2", ec="#DC2626", lw=1.5)
    ax.add_patch(r_yes)
    ax.text(6.8, 2.35, "Alert: Pneumonia Detected\nActivate Clinical Tabs", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#991B1B")
    ax.annotate('', xy=(7.8, 2.4), xytext=(8.4, 2.9), arrowprops=dict(facecolor='#DC2626', arrowstyle="->", lw=1.5))
    ax.text(8.0, 2.8, "YES", fontsize=7.5, fontweight='bold', color="#DC2626")
    
    # No (Down)
    r_no = patches.FancyBboxPatch((5.8, 0.8), 2.0, 0.7, boxstyle="round,pad=0.05", fc="#DCFCE7", ec="#16A34A", lw=1.5)
    ax.add_patch(r_no)
    ax.text(6.8, 1.15, "Alert: Normal Radiograph\nClear Lungs Guidance", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#166534")
    ax.annotate('', xy=(7.8, 1.15), xytext=(9.0, 2.4), arrowprops=dict(facecolor='#16A34A', arrowstyle="->", lw=1.5))
    ax.text(8.7, 1.8, "NO", fontsize=7.5, fontweight='bold', color="#16A34A")
    
    # Convergence to PDF Export
    pdf_box = patches.FancyBboxPatch((2.4, 1.4), 2.2, 0.8, boxstyle="round,pad=0.05", fc="#F3E8FF", ec="#7E22CE", lw=1.5)
    ax.add_patch(pdf_box)
    ax.text(3.5, 1.8, "CURB-65 & ReportLab\nPDF Report Export", ha='center', va='center', fontsize=8, fontweight='bold', color="#6B21A8")
    
    ax.annotate('', xy=(4.6, 1.8), xytext=(5.8, 2.35), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    ax.annotate('', xy=(4.6, 1.8), xytext=(5.8, 1.15), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    
    # End Circle
    end_outer = patches.Circle((1.0, 1.8), 0.25, fc="none", ec="#0F172A", lw=1.5)
    end_inner = patches.Circle((1.0, 1.8), 0.16, fc="#0F172A", ec="#0F172A")
    ax.add_patch(end_outer)
    ax.add_patch(end_inner)
    ax.text(1.0, 1.3, "End / Download", ha='center', fontsize=8, fontweight='bold', color="#1E293B")
    ax.annotate('', xy=(1.25, 1.8), xytext=(2.4, 1.8), arrowprops=dict(facecolor='#475569', arrowstyle="->", lw=1.5))
    
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig7_activity_diagram.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig7_activity_diagram.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 7")

# -----------------------------------------------------------------------------
# Figure 8: UML Sequence Diagram
# -----------------------------------------------------------------------------
def make_fig8():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    lifelines = [
        ("Clinician\n(User)", 1.2),
        ("Streamlit\n(Frontend)", 3.7),
        ("DenseNet & GradCAM\n(Inference)", 6.3),
        ("ReportLab\n(PDF Engine)", 8.8)
    ]
    
    for name, x in lifelines:
        # Header box
        rect = patches.FancyBboxPatch((x - 0.9, 5.1), 1.8, 0.7, boxstyle="round,pad=0.05", fc="#EFF6FF", ec="#1D4ED8", lw=1.2)
        ax.add_patch(rect)
        ax.text(x, 5.45, name, ha='center', va='center', fontsize=8, fontweight='bold', color="#1E3A8A")
        # Lifeline dash
        ax.plot([x, x], [0.6, 5.1], color="#94A3B8", linestyle="--", lw=1.2)
        
    messages = [
        (1.2, 3.7, 4.6, "1. Upload CXR & set threshold", True),
        (3.7, 6.3, 4.1, "2. Forward 224x224 tensor", True),
        (6.3, 6.3, 3.6, "3. DenseNet pass + Grad-CAM", False),
        (6.3, 3.7, 3.1, "4. Return score & thermal overlay", True),
        (3.7, 1.2, 2.6, "5. Render UI Tabs & Badges", True),
        (1.2, 3.7, 2.0, "6. Input CURB-65 vitals & Export", True),
        (3.7, 8.8, 1.5, "7. Compile PDF (embed CXR/CAM)", True),
        (8.8, 3.7, 1.0, "8. Return binary PDF byte stream", True),
        (3.7, 1.2, 0.6, "9. Deliver signed diagnostic report", True)
    ]
    
    for x1, x2, y, msg, is_arrow in messages:
        if is_arrow:
            ax.annotate('', xy=(x2, y), xytext=(x1, y),
                        arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', arrowstyle="->", lw=1.2))
            mid_x = (x1 + x2) / 2
            ax.text(mid_x, y + 0.1, msg, ha='center', fontsize=7.5, color="#1E293B", fontweight='bold')
        else:
            # Self call
            ax.plot([x1, x1 + 0.4, x1 + 0.4, x1], [y + 0.15, y + 0.15, y - 0.15, y - 0.15], color='#2563EB', lw=1.2)
            ax.annotate('', xy=(x1, y - 0.15), xytext=(x1 + 0.2, y - 0.15),
                        arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', arrowstyle="->", lw=1.2))
            ax.text(x1 + 0.5, y, msg, ha='left', va='center', fontsize=7.5, color="#1E293B", fontweight='bold')
            
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig8_sequence_diagram.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig8_sequence_diagram.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 8")

# -----------------------------------------------------------------------------
# Figure 9: Data Architecture Diagram
# -----------------------------------------------------------------------------
def make_fig9():
    fig, ax = plt.subplots(figsize=(10, 5.0), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis('off')
    
    # Outer Container
    outer = patches.FancyBboxPatch((0.5, 0.4), 9.0, 4.6, boxstyle="round,pad=0.1", fc="#F8FAFC", ec="#0284C7", lw=2)
    ax.add_patch(outer)
    ax.text(5.0, 4.7, "Stateless In-Memory Dataflow Pipeline (HIPAA Privacy Preserved)",
            ha='center', fontsize=10, fontweight='bold', color="#0369A1")
    
    entities = [
        ("Patient Demographic Data", 0.9, 2.7, 2.5, 1.4, "#E0F2FE", "#0284C7",
         ["Name: str", "MRN: str", "Age: int", "Gender: str"]),
        ("Radiographic Image Tensor", 3.8, 2.7, 2.5, 1.4, "#FEF3C7", "#D97706",
         ["Shape: (224, 224, 3)", "Dtype: float32", "Range: [0.0, 1.0]", "Lateral Lung Masks"]),
        ("Diagnostic Finding Object", 6.6, 2.7, 2.5, 1.4, "#FCE7F3", "#DB2777",
         ["P(Pneumonia): float", "Grad-CAM Matrix", "Consolidation Index", "Risk Category"]),
        ("CURB-65 Clinical Payload", 2.3, 0.8, 2.6, 1.4, "#DCFCE7", "#16A34A",
         ["Confusion: bool", "Urea > 7 mmol/L", "RR >= 30, BP < 90/60", "Score: 0 to 5"]),
        ("Compiled PDF Binary Stream", 5.2, 0.8, 2.6, 1.4, "#EDE9FE", "#7C3AED",
         ["BytesIO in-memory", "Letter vector canvas", "Dual CXR embeddings", "Physician sign-off"])
    ]
    
    for name, x, y, w, h, bg, border, fields in entities:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=bg, ec=border, lw=1.2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 0.25, name, ha='center', fontsize=8, fontweight='bold', color=border)
        ax.plot([x, x + w], [y + h - 0.35, y + h - 0.35], color=border, lw=1)
        curr_y = y + h - 0.55
        for f in fields:
            ax.text(x + 0.15, curr_y, f"• {f}", fontsize=7.2, color="#1F2937")
            curr_y -= 0.22
            
    # Connector arrows
    ax.annotate('', xy=(3.8, 3.4), xytext=(3.4, 3.4), arrowprops=dict(facecolor='#64748B', arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(6.6, 3.4), xytext=(6.3, 3.4), arrowprops=dict(facecolor='#64748B', arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(5.2, 1.5), xytext=(4.9, 1.5), arrowprops=dict(facecolor='#64748B', arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(6.5, 2.2), xytext=(7.8, 2.7), arrowprops=dict(facecolor='#64748B', arrowstyle="->", lw=1.2))
    
    plt.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig9_data_architecture.png")
    p2 = os.path.join(ARTIFACT_DIR, "fig9_data_architecture.png")
    plt.savefig(p1, bbox_inches='tight', dpi=300)
    plt.savefig(p2, bbox_inches='tight', dpi=300)
    plt.close()
    print("Generated Fig 9")

if __name__ == '__main__':
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    make_fig6()
    make_fig7()
    make_fig8()
    make_fig9()
    print("ALL DIAGRAMS GENERATED SUCCESSFULLY!")
