#!/usr/bin/env python3
"""Generate OpsForge investor PowerPoint (.pptx) with embedded diagram images."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
OUT_FILE = OUT_DIR / "OpsForge-Investor-Deck.pptx"
DIAGRAM_DIR = OUT_DIR / "_diagrams"

FOUNDER_NAME = "Md Mahdi Kaysar"
FUNDING_AMOUNT = "€350,000"
FUNDING_ROUND = "Pre-seed"
FUNDING_RUNWAY = "18-month runway"
CONTACT_EMAIL = "md.kaysar@useopsforge.com"
CONTACT_WEB = "useopsforge.com"
LOGO_PATH = OUT_DIR / "opsforge-logo.svg"


def ensure_deps():
    try:
        import pptx  # noqa: F401
        import matplotlib  # noqa: F401
    except ImportError:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "python-pptx", "matplotlib", "-q"]
        )


def create_diagrams():
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    DIAGRAM_DIR.mkdir(parents=True, exist_ok=True)
    paths = {}

    def save(name, fig):
        p = DIAGRAM_DIR / name
        fig.savefig(p, dpi=200, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        paths[name] = p

    # Architecture
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    for y, text, c in [
        (4.2, "Control Plane (SaaS)\nAI Planner | Temporal | Billing", "#E3F2FD"),
        (2.4, "Agent (Customer Cloud)\nGo | gRPC outbound | Sandbox", "#E8F5E9"),
        (0.6, "Docker Skills + Workloads", "#FFF3E0"),
    ]:
        ax.add_patch(FancyBboxPatch((1, y), 8, 1.4, boxstyle="round,pad=0.02", facecolor=c, edgecolor="#333"))
        ax.text(5, y + 0.7, text, ha="center", va="center", fontsize=11)
    ax.set_title("OpsForge Three-Layer Architecture", fontsize=14, fontweight="bold")
    save("arch.png", fig)

    # Flow
    fig, ax = plt.subplots(figsize=(12, 2.5))
    ax.axis("off")
    steps = ["Prompt", "Plan", "Confirm", "Workflow", "Agent", "Live"]
    for i, s in enumerate(steps):
        x = 0.5 + i * 1.9
        ax.add_patch(FancyBboxPatch((x, 0.5), 1.5, 1, boxstyle="round,pad=0.02", facecolor="#E3F2FD", edgecolor="#1565C0"))
        ax.text(x + 0.75, 1, s, ha="center", va="center", fontsize=10)
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + 1.55, 1), xytext=(x + 1.5, 1), arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.set_title("Execution Flow", fontsize=12, fontweight="bold")
    save("flow.png", fig)

    # MRR chart
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["100", "1K", "10K"], [4.9, 49, 490], color=["#1565c0", "#1976d2", "#42a5f5"])
    ax.set_ylabel("MRR (€ thousands)")
    ax.set_title("Revenue Scale Potential")
    save("mrr.png", fig)

    return paths


def add_title_slide(prs, title, subtitle=""):
    from pptx.util import Inches, Pt

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(2))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(22)


def add_content_slide(prs, title, bullets, image_path=None):
    from pptx.util import Inches, Pt

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tb.text_frame.paragraphs[0].text = title
    tb.text_frame.paragraphs[0].font.size = Pt(32)
    tb.text_frame.paragraphs[0].font.bold = True

    left = Inches(0.5)
    width = Inches(4.5) if image_path else Inches(9)
    body = slide.shapes.add_textbox(left, Inches(1.2), width, Inches(5.5))
    tf = body.text_frame
    tf.word_wrap = True
    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = b
        p.font.size = Pt(18)
        p.level = 0

    if image_path and Path(image_path).exists():
        slide.shapes.add_picture(str(image_path), Inches(5.2), Inches(1.2), width=Inches(4.3))


def build_pptx(diagrams):
    from pptx import Presentation

    prs = Presentation()
    prs.slide_width = int(13.333 * 914400)
    prs.slide_height = int(7.5 * 914400)

    add_title_slide(
        prs,
        "OpsForge AI",
        f"Autonomous DevOps — Inside Your Cloud\n{FOUNDER_NAME} · Founder & CEO\nInvestor Deck · May 2026 · Confidential",
    )

    add_content_slide(
        prs,
        "The Problem",
        [
            "DevOps is expensive — €250/hr consultants, SRE teams out of reach",
            "Tool sprawl — CI, monitoring, deploy, security = 3–5 subscriptions",
            "AI only advises — no safe execution inside customer cloud",
            "PaaS = vendor lock-in — data leaves the tenant",
            "Agencies lack unified automation across clients",
        ],
    )

    add_content_slide(
        prs,
        "The Solution",
        [
            "BYOC: customers bring VM / Kubernetes / on-prem",
            "Control plane: AI planning, Temporal, billing, skills registry",
            "Agent: outbound-only Go binary on customer infra",
            "Skills: Docker plugins (deploy, monitor, patch, cloud APIs)",
        ],
        diagrams.get("arch.png"),
    )

    add_content_slide(
        prs,
        "How It Works",
        [
            "User prompt → AI Planner clarifies",
            "Skill gap check + cost estimate + user confirmation",
            "Temporal workflow → agent executes skills",
            "Health checks → live deployment",
        ],
        diagrams.get("flow.png"),
    )

    add_content_slide(
        prs,
        "Product Tiers",
        [
            "Developer €29/mo — build, deploy, Git, SSL",
            "Agency €79/mo — monitor, auto-fix, multi-tenant, status pages",
            "Enterprise €149+/mo — K8s, security, cloud APIs, audit",
        ],
    )

    add_content_slide(
        prs,
        "Business Model",
        [
            "SaaS subscriptions + per-environment pricing",
            "Usage-based AI workflows",
            "Skill marketplace (70/30)",
            "80–95% gross margin; control plane €20–50/mo",
        ],
        diagrams.get("mrr.png"),
    )

    add_content_slide(
        prs,
        "Competition",
        [
            "Vercel/Netlify — hosted, lock-in",
            "Copilot Workspace — plans, no execution in your infra",
            "PagerDuty/incident.io — incidents, not deploy",
            "OpsForge — BYOC agent + skills + transparency",
        ],
    )

    add_content_slide(
        prs,
        "Roadmap",
        [
            "Days 1–30: Agent + AI Planner + 3 skills",
            "Days 31–60: Multi-tenant SaaS on OCI",
            "Days 61–90: First paying customers",
            "Year 1: €3k MRR, 100+ customers",
        ],
    )

    add_content_slide(
        prs,
        "The Ask",
        [
            f"Raising {FUNDING_AMOUNT} ({FUNDING_ROUND}, {FUNDING_RUNWAY})",
            "Product & engineering 60% — €210,000",
            "Go-to-market 25% — €87,500",
            "Operations & legal 15% — €52,500",
            "MVP + 10 agency partners + €3k MRR in 12 months",
        ],
    )

    add_content_slide(
        prs,
        "Team",
        [
            f"{FOUNDER_NAME} — Founder & CEO",
            "Agentic DevOps inside the customer's cloud",
            "Dublin, Ireland · micro-SaaS & cloud infrastructure",
            "OpsForge-AI open-core prototype",
        ],
    )

    add_title_slide(
        prs,
        "Thank You",
        f"{FOUNDER_NAME}\n{CONTACT_EMAIL} · {CONTACT_WEB} · GitHub: OpsForge-AI",
    )

    prs.save(OUT_FILE)
    print(f"Saved: {OUT_FILE} ({OUT_FILE.stat().st_size} bytes)")


def main():
    ensure_deps()
    print("Creating diagrams...")
    diagrams = create_diagrams()
    print("Building PowerPoint...")
    build_pptx(diagrams)
    print("Done. Also open OpsForge-Investor-Deck.html in a browser for full visuals.")


if __name__ == "__main__":
    main()
