#!/usr/bin/env python3
"""Generate OpsForge AI Platform Word document (.docx) with PNG diagrams."""
from __future__ import annotations

import subprocess
import sys
from datetime import date
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = OUTPUT_DIR / "OpsForge AI Platform - Master Document.docx"
DIAGRAM_DIR = OUTPUT_DIR / "_diagrams"


def ensure_deps():
    try:
        import docx  # noqa: F401
        import matplotlib  # noqa: F401
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "matplotlib", "-q"])


def create_diagrams():
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    DIAGRAM_DIR.mkdir(parents=True, exist_ok=True)
    paths = {}

    def save_fig(name, fig):
        p = DIAGRAM_DIR / name
        fig.savefig(p, dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        paths[name] = p

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    boxes = [
        (1, 7.5, 8, 1.8, "Control Plane (SaaS)\nAPI | Auth | AI Planner | Temporal | Skill Registry | Billing"),
        (1, 4.8, 8, 1.8, "Agent (Customer VM / Kubernetes)\nGo binary | gRPC outbound | Skill Manager | Sandbox"),
        (1, 2.0, 8, 1.8, "Skills + Workloads (Docker)\nDeploy | Monitor | Cloud APIs | AIOps modules"),
    ]
    for (x, y, w, h, text), c in zip(
        boxes, ["#E3F2FD", "#E8F5E9", "#FFF3E0"]
    ):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", linewidth=1.5, edgecolor="#333", facecolor=c))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9)
    for y1, y2 in [(7.5, 6.6), (4.8, 3.8)]:
        ax.annotate("", xy=(5, y2), xytext=(5, y1), arrowprops=dict(arrowstyle="->", lw=2))
    ax.set_title("OpsForge Platform Architecture", fontsize=14, fontweight="bold", pad=12)
    save_fig("arch_three_layer.png", fig)

    fig, ax = plt.subplots(figsize=(11, 4))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 3)
    ax.axis("off")
    steps = ["User\nPrompt", "AI Planner\nClarify", "Skill Gap\nCheck", "Plan +\nConfirm", "Temporal\nWorkflow", "Agent +\nSkills", "Done"]
    xs = [0.3 + i * 1.55 for i in range(len(steps))]
    for i, (x, s) in enumerate(zip(xs, steps)):
        ax.add_patch(FancyBboxPatch((x, 0.8), 1.2, 1.4, boxstyle="round,pad=0.02", facecolor="#E3F2FD", edgecolor="#1565C0"))
        ax.text(x + 0.6, 1.5, s, ha="center", va="center", fontsize=8)
        if i < len(steps) - 1:
            ax.annotate("", xy=(xs[i + 1], 1.5), xytext=(x + 1.2, 1.5), arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.set_title("End-to-End Execution Flow", fontsize=13, fontweight="bold")
    save_fig("flow_execution.png", fig)

    return paths


def set_cell_shading(cell, fill_hex: str):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill_hex)
    cell._tc.get_or_add_tcPr().append(shading)


def add_table(doc, headers, rows, header_fill="D9E2F3"):
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        set_cell_shading(hdr[i], header_fill)
        for p in hdr[i].paragraphs:
            for r in p.runs:
                r.bold = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            table.rows[ri + 1].cells[ci].text = str(val)
    doc.add_paragraph()


def add_prompt_block(doc, title, prompt, tier, expected):
    from docx.shared import Pt
    p = doc.add_paragraph()
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(12)
    p = doc.add_paragraph()
    r = p.add_run("Subscription tier: ")
    r.bold = True
    p.add_run(tier)
    p = doc.add_paragraph()
    r = p.add_run("Example prompt:")
    r.bold = True
    doc.add_paragraph(prompt, style="Intense Quote")
    p = doc.add_paragraph()
    r = p.add_run("Expected platform behavior:")
    r.bold = True
    doc.add_paragraph(expected, style="List Bullet")


def build_document(diagram_paths):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt

    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)

    t = doc.add_heading("OpsForge AI Platform", 0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("Master Product, Architecture & Business Document")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta = doc.add_paragraph(f"Version 1.0 | {date.today():%B %d, %Y} | Confidential")
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()

    doc.add_heading("1. Executive Summary", level=1)
    doc.add_paragraph(
        "OpsForge AI Platform is an agentic DevOps system: customers bring their own infrastructure; "
        "a Go agent runs with outbound-only connectivity; the control plane provides AI planning, "
        "Temporal orchestration, billing, and Docker-based skills."
    )

    doc.add_heading("7. Prompt Examples (see .doc for full set)", level=1)
    add_prompt_block(
        doc,
        "Example — Monitoring SaaS on OCI",
        "Create a multi-tenant monitoring SaaS with Next.js, Go, PostgreSQL, Redis, deploy to OKE on Oracle Cloud. Include SSL checks and status pages.",
        "Agency €79/mo",
        "Clarifies stack; skill gap check; 20-step plan with cost estimate; Temporal workflow on confirm.",
    )

    if "arch_three_layer.png" in diagram_paths:
        doc.add_picture(str(diagram_paths["arch_three_layer.png"]), width=Inches(6))
    if "flow_execution.png" in diagram_paths:
        doc.add_picture(str(diagram_paths["flow_execution.png"]), width=Inches(6.5))

    doc.add_paragraph("Open OpsForge AI Platform - Master Document.doc for the complete 15-section document with all prompt examples.")
    return doc


def main():
    ensure_deps()
    print("Creating diagrams...")
    paths = create_diagrams()
    print("Building document...")
    doc = build_document(paths)
    doc.save(OUTPUT_FILE)
    print(f"Saved: {OUTPUT_FILE} ({OUTPUT_FILE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
