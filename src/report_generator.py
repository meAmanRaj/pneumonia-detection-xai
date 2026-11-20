"""
Clinical Medical PDF Diagnostic Report Generator.
Generates an official, publication-quality radiological PDF report
incorporating patient demographics, AI findings, Grad-CAM overlays, and triage.
"""

import io
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime
from PIL import Image

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle,
        Image as RLImage,
        KeepTogether,
        HRFlowable,
    )
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
except ImportError:
    pass


def generate_clinical_pdf_report(
    patient_info: Dict[str, Any],
    diagnostic_results: Dict[str, Any],
    original_pil_img: Image.Image,
    overlay_pil_img: Image.Image,
) -> bytes:
    """
    Constructs a comprehensive, multi-section clinical PDF report.
    Returns bytes of the compiled PDF.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    header_title_style = ParagraphStyle(
        "HeaderTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=16,
        textColor=colors.HexColor("#1a365d"),
        alignment=TA_CENTER,
        spaceAfter=4,
    )

    header_sub_style = ParagraphStyle(
        "HeaderSub",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        textColor=colors.HexColor("#4a5568"),
        alignment=TA_CENTER,
        spaceAfter=12,
    )

    section_heading = ParagraphStyle(
        "SectionHeading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        textColor=colors.HexColor("#2b6cb0"),
        spaceBefore=8,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "BodyTextCustom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        textColor=colors.HexColor("#2d3748"),
        leading=12,
    )

    body_bold = ParagraphStyle(
        "BodyBoldCustom",
        parent=body_style,
        fontName="Helvetica-Bold",
    )

    story = []

    # 1. Header Banner
    story.append(Paragraph("DEPARTMENT OF THORACIC RADIOLOGY & PULMONOLOGY", header_title_style))
    story.append(
        Paragraph(
            "AI-Assisted Diagnostic Screening & Explainable AI (Grad-CAM) Evaluation Report",
            header_sub_style,
        )
    )
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#3182ce"), spaceAfter=10))

    # 2. Patient Demographics & Exam Metadata Table
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    p_name = patient_info.get("name", "Anonymous Patient")
    p_age = str(patient_info.get("age", "N/A"))
    p_gender = patient_info.get("gender", "Unspecified")
    p_id = patient_info.get("id", "MRN-" + datetime.now().strftime("%m%d-%H%M"))
    physician = patient_info.get("physician", "Dr. Clinician, M.D.")

    patient_table_data = [
        [
            Paragraph(f"<b>Patient Name:</b> {p_name}", body_style),
            Paragraph(f"<b>Patient ID (MRN):</b> {p_id}", body_style),
        ],
        [
            Paragraph(f"<b>Age / Gender:</b> {p_age} yrs / {p_gender}", body_style),
            Paragraph(f"<b>Date & Time:</b> {now_str}", body_style),
        ],
        [
            Paragraph(f"<b>Referring Physician:</b> {physician}", body_style),
            Paragraph(f"<b>Modality:</b> Digital Chest Radiography (CXR - AP/PA)", body_style),
        ],
    ]

    p_table = Table(patient_table_data, colWidths=[270, 270])
    p_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f7fafc")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e0")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(p_table)
    story.append(Spacer(1, 10))

    # 3. Diagnostic Summary & Classification Box
    is_pneumonia = diagnostic_results.get("is_pneumonia", False)
    prob_pneumonia = diagnostic_results.get("prob_pneumonia", 0.0)
    confidence = diagnostic_results.get("confidence", 0.0)
    lobe_location = diagnostic_results.get("lobe_location", "Diffuse Parenchyma")
    curb_score = diagnostic_results.get("curb_score", None)
    curb_triage = diagnostic_results.get("curb_triage", "Standard Review")

    if is_pneumonia:
        diag_text = "POSITIVE FOR PNEUMONIA (CONSOLIDATION / INFILTRATES PRESENT)"
        diag_bg = colors.HexColor("#fff5f5")
        diag_border = colors.HexColor("#e53e3e")
        diag_color = colors.HexColor("#9b2c2c")
    else:
        diag_text = "NEGATIVE FOR PNEUMONIA (CLEAR LUNG PARENCHYMA)"
        diag_bg = colors.HexColor("#f0fff4")
        diag_border = colors.HexColor("#38a169")
        diag_color = colors.HexColor("#22543d")

    diag_style = ParagraphStyle(
        "DiagStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        textColor=diag_color,
        alignment=TA_CENTER,
    )

    triage_info_str = f" | <b>CURB-65 Severity:</b> Score {curb_score} ({curb_triage})" if curb_score is not None else ""

    summary_table_data = [
        [Paragraph(f"<b>PRIMARY AI DIAGNOSTIC FINDING:</b><br/>{diag_text}", diag_style)],
        [
            Paragraph(
                f"<b>Confidence:</b> {confidence * 100:.1f}% &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"<b>Pneumonia Probability:</b> {prob_pneumonia:.4f} &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"<b>Predominant Area:</b> {lobe_location}{triage_info_str}",
                ParagraphStyle("SubDiag", parent=body_style, alignment=TA_CENTER, fontSize=8),
            )
        ],
    ]

    s_table = Table(summary_table_data, colWidths=[540])
    s_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), diag_bg),
                ("BOX", (0, 0), (-1, -1), 1.5, diag_border),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(s_table)
    story.append(Spacer(1, 10))

    # 4. Radiological Imagery: Original CXR vs. Grad-CAM Saliency Overlay
    story.append(Paragraph("RADIOLOGICAL IMAGING & VISUAL EVIDENCE LOCALIZATION (GRAD-CAM)", section_heading))

    # Save images to temp in-memory buffers
    orig_buf = io.BytesIO()
    original_pil_img.save(orig_buf, format="PNG")
    orig_buf.seek(0)

    over_buf = io.BytesIO()
    overlay_pil_img.save(over_buf, format="PNG")
    over_buf.seek(0)

    img_size = 175
    rl_orig = RLImage(orig_buf, width=img_size, height=img_size)
    rl_over = RLImage(over_buf, width=img_size, height=img_size)

    images_table_data = [
        [rl_orig, rl_over],
        [
            Paragraph("<b>Figure 1:</b> Original Frontal Radiograph (CXR)", ParagraphStyle("Capt", parent=body_style, alignment=TA_CENTER)),
            Paragraph("<b>Figure 2:</b> Grad-CAM Activation Heatmap Overlay", ParagraphStyle("Capt", parent=body_style, alignment=TA_CENTER)),
        ],
    ]

    img_table = Table(images_table_data, colWidths=[270, 270])
    img_table.setStyle(
        TableStyle(
            [
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(img_table)
    story.append(Spacer(1, 10))

    # 5. Objective Clinical Findings & Radiologist Impression
    story.append(Paragraph("QUANTITATIVE PARENCHYMAL FINDINGS & INTERPRETATION", section_heading))

    max_ratio = diagnostic_results.get("max_lung_ratio", 0.0)
    max_consol = diagnostic_results.get("max_consolidation", 0.0)
    asymmetry = diagnostic_results.get("thoracic_asymmetry", 0.0)

    findings_text = (
        f"• <b>Parenchymal-to-Mediastinal Density Ratio:</b> {max_ratio:.2f} (Standard healthy threshold &lt; 0.75).<br/>"
        f"• <b>Alveolar Consolidation Index:</b> {max_consol * 100:.1f}% of lateral lung field occupied by high-attenuation opacities.<br/>"
        f"• <b>Thoracic Hemithorax Density Asymmetry:</b> {asymmetry:.3f} (Significant asymmetry indicates focal or lobar consolidation).<br/>"
        f"• <b>Grad-CAM Explainable AI Saliency:</b> "
    )

    if is_pneumonia:
        findings_text += (
            f"Thermal activation demonstrates significant focal gradient concentration over the {lobe_location}, "
            "indicating pathological alveolar exudate or bronchopneumonic consolidation driving the neural classification."
        )
    else:
        findings_text += (
            "Thermal activation exhibits diffuse, low-intensity background distribution centered on non-pathological "
            "cardiac and diaphragmatic anatomical landmarks with no focal parenchymal consolidation identified."
        )

    story.append(Paragraph(findings_text, body_style))
    story.append(Spacer(1, 8))

    # 6. Action Plan & Care Recommendations
    story.append(Paragraph("RECOMMENDED CLINICAL ACTION PLAN & FOLLOW-UP", section_heading))

    if is_pneumonia:
        plan_text = (
            "1. <b>Physician Consultation:</b> Urgent clinical evaluation by a medical officer for prescription of etiology-specific antimicrobials.<br/>"
            "2. <b>Respiratory Monitoring:</b> Monitor peripheral pulse oximetry (SpO2) every 4–6 hours; maintain SpO2 &gt; 92%.<br/>"
            "3. <b>Pulmonary Care:</b> Practice positional drainage, incentive spirometry, and maintain active hydration to thin secretions.<br/>"
            "4. <b>Emergency Red Flags:</b> Immediate hospitalization if patient exhibits confusion, central cyanosis, SpO2 &lt; 90%, or hemoptysis."
        )
    else:
        plan_text = (
            "1. <b>Symptom Correlation:</b> Radiographic findings are within normal limits. Correlate with upper respiratory clinical symptoms.<br/>"
            "2. <b>Supportive Care:</b> Rest, hydration, and fever control as required for viral or non-pulmonary illness.<br/>"
            "3. <b>Re-evaluation:</b> If respiratory symptoms persist or worsen beyond 72 hours, consider repeat CXR to rule out early occult disease."
        )

    story.append(Paragraph(plan_text, body_style))
    story.append(Spacer(1, 14))

    # 7. Signature & Attestation Block
    sign_table_data = [
        [
            Paragraph("<b>Attending Radiologist / AI Specialist:</b><br/><br/>_____________________________________<br/>Aman Raj &amp; Raaghav Sharma<br/><i>Medical AI Research Division</i>", body_style),
            Paragraph("<b>Clinical Verification &amp; Seal:</b><br/><br/>_____________________________________<br/>Authorized Medical Signature<br/><i>Date Verified: " + datetime.now().strftime("%b %d, %Y") + "</i>", body_style),
        ]
    ]
    sign_table = Table(sign_table_data, colWidths=[270, 270])
    sign_table.setStyle(
        TableStyle(
            [
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(KeepTogether(sign_table))
    story.append(Spacer(1, 10))

    # 8. Disclaimer Footer
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#a0aec0"), spaceAfter=6))
    disclaimer = (
        "<b>CLINICAL DISCLAIMER:</b> This report is generated by an Artificial Intelligence and Explainable AI (Grad-CAM) "
        "decision support prototype. It is intended for educational, research, and assistive screening purposes. All findings "
        "must be verified by a board-certified radiologist or licensed physician prior to initiating clinical therapy."
    )
    story.append(Paragraph(disclaimer, ParagraphStyle("Disc", parent=body_style, fontSize=6.5, textColor=colors.HexColor("#718096"), leading=8)))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
