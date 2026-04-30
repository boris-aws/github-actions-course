from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.flowables import Flowable


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "output" / "pdf"
PDF_PATH = OUT_DIR / "github-actions-visual-bootcamp.pdf"


PALETTE = {
    "ink": colors.HexColor("#172033"),
    "muted": colors.HexColor("#5B6577"),
    "paper": colors.HexColor("#F7F9FC"),
    "blue": colors.HexColor("#2563EB"),
    "green": colors.HexColor("#0F8B6F"),
    "amber": colors.HexColor("#D97706"),
    "red": colors.HexColor("#C2410C"),
    "violet": colors.HexColor("#6D28D9"),
    "line": colors.HexColor("#D6DDE8"),
    "code_bg": colors.HexColor("#101827"),
}


class Diagram(Flowable):
    def __init__(self, kind, width=6.8 * inch, height=1.7 * inch):
        super().__init__()
        self.kind = kind
        self.width = width
        self.height = height

    def draw_box(self, x, y, w, h, text, fill, stroke=None):
        c = self.canv
        stroke = stroke or PALETTE["line"]
        c.setFillColor(fill)
        c.setStrokeColor(stroke)
        c.roundRect(x, y, w, h, 6, stroke=1, fill=1)
        c.setFillColor(PALETTE["ink"])
        c.setFont("Helvetica-Bold", 8.5)
        for i, line in enumerate(text.split("\n")):
            c.drawCentredString(x + w / 2, y + h / 2 + 4 - (i * 10), line)

    def arrow(self, x1, y1, x2, y2, color=None):
        c = self.canv
        color = color or PALETTE["muted"]
        c.setStrokeColor(color)
        c.setLineWidth(1.5)
        c.line(x1, y1, x2, y2)
        c.setFillColor(color)
        c.line(x2, y2, x2 - 5, y2 + 3)
        c.line(x2, y2, x2 - 5, y2 - 3)

    def draw(self):
        if self.kind == "hierarchy":
            labels = ["Repository", "Workflow\nYAML", "Event", "Job", "Step"]
            fills = [
                colors.HexColor("#DBEAFE"),
                colors.HexColor("#E0F2FE"),
                colors.HexColor("#DCFCE7"),
                colors.HexColor("#FEF3C7"),
                colors.HexColor("#FCE7F3"),
            ]
            x = 8
            y = 42
            w = 88
            h = 44
            for i, label in enumerate(labels):
                self.draw_box(x + i * 98, y, w, h, label, fills[i])
                if i < len(labels) - 1:
                    self.arrow(x + i * 98 + w + 2, y + h / 2, x + (i + 1) * 98 - 3, y + h / 2)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.setFont("Helvetica", 8)
            self.canv.drawString(8, 18, "Mental model: an event selects a workflow; the workflow schedules jobs; each job runs ordered steps.")
        elif self.kind == "event_flow":
            labels = ["Push or PR", "GitHub\nmatches YAML", "Queue run", "Fresh\nrunner VM", "Logs +\nstatus"]
            fills = [colors.HexColor("#DCFCE7"), colors.HexColor("#DBEAFE"), colors.HexColor("#FEE2E2"), colors.HexColor("#FEF3C7"), colors.HexColor("#EDE9FE")]
            x = 12
            y = 46
            for i, label in enumerate(labels):
                self.draw_box(x + i * 95, y, 82, 44, label, fills[i])
                if i < len(labels) - 1:
                    self.arrow(x + i * 95 + 84, y + 22, x + (i + 1) * 95 - 4, y + 22)
            self.canv.setFont("Helvetica", 8)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.drawString(12, 20, "Every job starts clean. Share data explicitly with outputs, caches, or artifacts.")
        elif self.kind == "dependencies":
            self.draw_box(25, 82, 80, 34, "lint", colors.HexColor("#DBEAFE"))
            self.draw_box(25, 28, 80, 34, "test", colors.HexColor("#DCFCE7"))
            self.draw_box(180, 55, 90, 38, "build\nneeds both", colors.HexColor("#FEF3C7"))
            self.draw_box(345, 55, 105, 38, "deploy\nneeds build", colors.HexColor("#FCE7F3"))
            self.arrow(105, 99, 180, 78)
            self.arrow(105, 45, 180, 72)
            self.arrow(270, 74, 345, 74)
            self.canv.setFont("Helvetica", 8)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.drawString(25, 12, "Use needs to model pipeline phases and stop deployments when quality gates fail.")
        elif self.kind == "outputs":
            self.draw_box(18, 72, 92, 36, "build job", colors.HexColor("#DBEAFE"))
            self.draw_box(150, 72, 92, 36, "step writes\nGITHUB_OUTPUT", colors.HexColor("#E0F2FE"))
            self.draw_box(282, 72, 92, 36, "job output", colors.HexColor("#FEF3C7"))
            self.draw_box(414, 72, 92, 36, "deploy reads\nneeds.build", colors.HexColor("#DCFCE7"))
            self.draw_box(150, 18, 92, 36, "upload\nartifact", colors.HexColor("#FCE7F3"))
            self.draw_box(414, 18, 92, 36, "download\nartifact", colors.HexColor("#F5F3FF"))
            self.arrow(110, 90, 150, 90)
            self.arrow(242, 90, 282, 90)
            self.arrow(374, 90, 414, 90)
            self.arrow(242, 36, 414, 36)
            self.canv.setFont("Helvetica", 8)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.drawString(18, 116, "Outputs move small values. Artifacts move files.")
        elif self.kind == "env_gate":
            self.draw_box(28, 70, 90, 38, "deploy job", colors.HexColor("#DBEAFE"))
            self.draw_box(168, 70, 110, 38, "environment:\nproduction", colors.HexColor("#FEF3C7"))
            self.draw_box(328, 70, 110, 38, "required\nreviewer", colors.HexColor("#FCE7F3"))
            self.draw_box(228, 18, 110, 38, "deployment\ncontinues", colors.HexColor("#DCFCE7"))
            self.arrow(118, 89, 168, 89)
            self.arrow(278, 89, 328, 89)
            self.arrow(383, 70, 338, 56)
            self.canv.setFont("Helvetica", 8)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.drawString(28, 116, "Environment rules add human approval and audit history before sensitive deploys.")
        elif self.kind == "matrix":
            cols = ["Node 18", "Node 20", "Node 22"]
            rows = ["Ubuntu", "Windows"]
            for r, row in enumerate(rows):
                for col, label in enumerate(cols):
                    self.draw_box(65 + col * 118, 70 - r * 48, 92, 34, f"{row}\n{label}", colors.HexColor("#E0F2FE"))
            self.canv.setFont("Helvetica-Bold", 9)
            self.canv.setFillColor(PALETTE["ink"])
            self.canv.drawString(25, 120, "Matrix = OS x Node version = 6 parallel jobs")
        elif self.kind == "oidc":
            labels = ["Workflow", "OIDC token", "Cloud IAM\ntrust policy", "Short-lived\ncredentials"]
            fills = [colors.HexColor("#DBEAFE"), colors.HexColor("#EDE9FE"), colors.HexColor("#FEF3C7"), colors.HexColor("#DCFCE7")]
            x = 25
            y = 60
            for i, label in enumerate(labels):
                self.draw_box(x + i * 112, y, 96, 42, label, fills[i])
                if i < len(labels) - 1:
                    self.arrow(x + i * 112 + 98, y + 21, x + (i + 1) * 112 - 3, y + 21)
            self.canv.setFont("Helvetica", 8)
            self.canv.setFillColor(PALETTE["muted"])
            self.canv.drawString(25, 24, "OIDC removes long-lived cloud keys from GitHub secrets.")


def make_styles():
    base = getSampleStyleSheet()
    base.add(ParagraphStyle(name="TitleBig", fontName="Helvetica-Bold", fontSize=30, leading=34, textColor=colors.white, alignment=TA_CENTER))
    base.add(ParagraphStyle(name="Subtitle", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#E7EEF8"), alignment=TA_CENTER))
    base.add(ParagraphStyle(name="H1x", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=PALETTE["ink"], spaceAfter=10))
    base.add(ParagraphStyle(name="H2x", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=PALETTE["blue"], spaceBefore=8, spaceAfter=6))
    base.add(ParagraphStyle(name="Bodyx", fontName="Helvetica", fontSize=9.6, leading=13.5, textColor=PALETTE["ink"], spaceAfter=6))
    base.add(ParagraphStyle(name="Smallx", fontName="Helvetica", fontSize=8.2, leading=11, textColor=PALETTE["muted"]))
    base.add(ParagraphStyle(name="CalloutTitle", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=PALETTE["ink"]))
    base.add(ParagraphStyle(name="CenterSmall", fontName="Helvetica", fontSize=8, leading=10, alignment=TA_CENTER, textColor=PALETTE["muted"]))
    return base


STYLES = make_styles()


def page_bg(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(PALETTE["paper"])
    canvas.rect(0, A4[1] - 42, A4[0], 42, fill=1, stroke=0)
    canvas.setFillColor(PALETTE["muted"])
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(44, A4[1] - 25, "GitHub Actions Visual Bootcamp")
    canvas.drawRightString(A4[0] - 44, A4[1] - 25, f"Page {doc.page}")
    canvas.setStrokeColor(PALETTE["line"])
    canvas.line(44, 34, A4[0] - 44, 34)
    canvas.restoreState()


def cover_bg(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(PALETTE["ink"])
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(PALETTE["blue"])
    canvas.rect(0, 0, A4[0], 165, fill=1, stroke=0)
    canvas.setFillColor(PALETTE["green"])
    canvas.rect(0, 0, 190, A4[1], fill=1, stroke=0)
    canvas.setStrokeColor(colors.white)
    canvas.setLineWidth(1)
    for i in range(8):
        canvas.setStrokeAlpha(0.12)
        canvas.line(220 + i * 38, 190, 80 + i * 26, 740)
    canvas.restoreState()


def para(text, style="Bodyx"):
    return Paragraph(text, STYLES[style])


def code(text):
    block = Preformatted(
        text.strip("\n"),
        ParagraphStyle(
            name="Code",
            fontName="Courier",
            fontSize=7.3,
            leading=9.2,
            textColor=colors.HexColor("#E8EEF9"),
            leftIndent=0,
            rightIndent=0,
            spaceBefore=4,
            spaceAfter=8,
        ),
    )
    table = Table([[block]], colWidths=[6.75 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALETTE["code_bg"]),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#26324A")),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def callout(title, body, tone="blue"):
    fill = {
        "blue": colors.HexColor("#EFF6FF"),
        "green": colors.HexColor("#ECFDF5"),
        "amber": colors.HexColor("#FFFBEB"),
        "red": colors.HexColor("#FEF2F2"),
        "violet": colors.HexColor("#F5F3FF"),
    }[tone]
    stroke = {
        "blue": colors.HexColor("#93C5FD"),
        "green": colors.HexColor("#6EE7B7"),
        "amber": colors.HexColor("#FBBF24"),
        "red": colors.HexColor("#FCA5A5"),
        "violet": colors.HexColor("#C4B5FD"),
    }[tone]
    table = Table(
        [[para(title, "CalloutTitle")], [para(body, "Smallx")]],
        colWidths=[6.75 * inch],
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), fill),
                ("BOX", (0, 0), (-1, -1), 0.8, stroke),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return table


def lesson(title, goal, diagram_kind, bullets, practice, lab=None, warning=None):
    flow = [para(title, "H1x"), callout("Learning goal", goal, "blue")]
    if diagram_kind:
        kinds = diagram_kind if isinstance(diagram_kind, list) else [diagram_kind]
        for kind in kinds:
            flow += [Spacer(1, 5), Diagram(kind), Spacer(1, 6)]
    flow.append(para("Core ideas", "H2x"))
    for item in bullets:
        flow.append(para(f"- {item}", "Bodyx"))
    if warning:
        flow.append(callout("Watch for this", warning, "amber"))
    if lab:
        flow.append(callout("Hands-on lab", lab, "green"))
    flow.append(para("Reinforcement questions", "H2x"))
    for i, item in enumerate(practice, 1):
        flow.append(para(f"{i}. {item}", "Bodyx"))
    flow.append(PageBreak())
    return flow


def build_story():
    story = []
    story += [
        Spacer(1, 245),
        para("GitHub Actions", "TitleBig"),
        para("Visual Bootcamp Course", "TitleBig"),
        Spacer(1, 12),
        para("A 2-day, hands-on path from first workflow to production-style CI/CD", "Subtitle"),
        Spacer(1, 170),
        para("Built from the DEVOPSDYNAMO 2026 guide and reorganized for efficient practice.", "Subtitle"),
        PageBreak(),
    ]

    story += [
        para("Course Map", "H1x"),
        para("Use this course as a focused bootcamp. Read a lesson, inspect the diagram, answer the questions, then run the matching lab before moving on.", "Bodyx"),
        Table(
            [
                ["Day 1", "Foundations", "Mental model, first workflow, syntax, events, jobs, runners, actions"],
                ["Day 2", "Production patterns", "Secrets, environments, matrices, caching, reusable workflows, security, debugging"],
                ["Capstone", "Build it", "Lint, test, build, artifact handoff, staging gate, production approval"],
            ],
            colWidths=[0.9 * inch, 1.6 * inch, 4.2 * inch],
            style=[
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EFF6FF")),
                ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#ECFDF5")),
                ("BACKGROUND", (0, 2), (-1, 2), colors.HexColor("#FFFBEB")),
                ("BOX", (0, 0), (-1, -1), 0.6, PALETTE["line"]),
                ("INNERGRID", (0, 0), (-1, -1), 0.4, PALETTE["line"]),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("LEADING", (0, 0), (-1, -1), 11),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ],
        ),
        Spacer(1, 12),
        callout("How to study efficiently", "Do not memorize every key. Learn the hierarchy, then practice reading YAML out loud: trigger, permissions, jobs, runner, steps, data passed forward.", "violet"),
        PageBreak(),
    ]

    lessons = [
        ("Module 1 - Mental Model and Architecture", "Explain what happens from repo event to runner execution.", "hierarchy",
         ["GitHub Actions is event-driven automation built into a repository.",
          "A workflow is a YAML file in .github/workflows/.",
          "Events select workflows; jobs run on isolated runners; steps run commands or actions.",
          "Each job starts on a fresh machine, so sharing files requires artifacts, caches, or outputs."],
         ["Name the five hierarchy levels from repository to step.",
          "Why does job isolation surprise new users?",
          "A test job creates coverage.xml. What must happen before a deploy job can read it?"],
         "Open the starter repo and locate every workflow file. Identify trigger, job, runner, and each step.",
         "Assuming files automatically exist in the next job is the most common early mistake."),
        ("Module 2 - Your First CI Workflow", "Create a minimal CI workflow and understand every line.", "event_flow",
         ["Use on: push and on: pull_request for normal CI.",
          "Use actions/checkout before commands that need repository files.",
          "Prefer npm ci in CI because it installs from the lockfile.",
          "Logs are attached to each step, which makes failures easier to localize."],
         ["What does actions/checkout do?",
          "Why is npm ci preferred over npm install in a CI workflow?",
          "If the workflow only triggers on main, will it run on a feature branch push?"],
         "Complete labs/starter/.github/workflows/01-ci.yml, then compare with the solution."),
        ("Module 3 - Syntax, Events, and Contexts", "Read a workflow anatomy and know where dynamic data comes from.", None,
         ["Contexts expose runtime data: github, env, secrets, steps, matrix, needs, runner, and job.",
          "Expressions use ${{ ... }} and are evaluated by GitHub before a shell command runs.",
          "Use workflow_dispatch for manual runs with typed inputs.",
          "Use concurrency to prevent overlapping deploys to the same target."],
         ["Which context contains the branch name?",
          "What problem does concurrency cancel-in-progress solve?",
          "When should workflow_dispatch be used instead of push?"],
         "Add a manual input named environment to the dispatch workflow exercise.",
         "User-controlled expression values can become shell injection risks when placed directly in run."),
        ("Module 4 - Jobs, Steps, Outputs, and Dependencies", "Model a multi-job pipeline using needs and outputs.", ["dependencies", "outputs"],
         ["Jobs run independently unless connected with needs.",
          "Step outputs are written to GITHUB_OUTPUT.",
          "Job outputs expose selected step outputs to dependent jobs.",
          "Use timeouts so hung jobs fail predictably."],
         ["What does needs: [lint, test] guarantee?",
          "Where does a step write output values?",
          "Why should each job have timeout-minutes?"],
         "Finish 03-outputs-artifacts.yml so build passes a version into deploy."),
        ("Module 5 - Actions and Composite Actions", "Choose between marketplace actions, raw commands, and local composite actions.", None,
         ["uses calls a packaged action; run executes a shell command.",
          "Pin important third-party actions to a commit SHA for stronger supply-chain control.",
          "Composite actions are useful for repeated local setup steps.",
          "Audit actions before granting secrets or write permissions."],
         ["When would you use a composite action?",
          "What is the difference between uses and run?",
          "Why is pinning actions stronger than using floating tags?"],
         "Inspect .github/actions/setup-node-project/action.yml and call it from a workflow."),
        ("Module 6 - Secrets, Variables, and Environments", "Separate sensitive data, non-sensitive config, and protected deployments.", "env_gate",
         ["Secrets are encrypted and masked in logs, but they are not available to untrusted fork PRs.",
          "Variables are for non-sensitive configuration.",
          "Environments can require reviewers before production deploys.",
          "Set explicit permissions instead of relying on defaults."],
         ["Should an API key be a secret or a variable?",
          "Why might a secret be empty in a forked pull request?",
          "What does an environment approval gate protect?"],
         "Add staging and production environment names to the deployment-gate workflow.",
         "Never echo secrets for debugging. Use add-mask for dynamic sensitive values."),
        ("Module 7 - Matrix Builds, Caching, and Artifacts", "Speed up feedback while testing across versions and sharing files safely.", "matrix",
         ["A matrix expands one job definition into many job runs.",
          "Use exclude and max-parallel to control cost and noise.",
          "Cache dependencies using lockfile hashes, not source-code hashes.",
          "Artifacts store build outputs and reports for later jobs or download."],
         ["How many jobs come from 2 operating systems and 3 Node versions?",
          "What should be included in a stable npm cache key?",
          "Cache or artifact: which one should store test coverage for review?"],
         "Complete the matrix and artifact workflow, then compare generated job names."),
        ("Module 8 - Reusable Workflows and Real Pipelines", "Avoid copy-paste by extracting shared pipeline behavior.", None,
         ["Reusable workflows are triggered with workflow_call.",
          "Call reusable workflows from product repos with uses: owner/repo/.github/workflows/file.yml@ref.",
          "Docker pipelines usually authenticate, build, tag, and push.",
          "Terraform pipelines usually plan on pull request and apply on merge."],
         ["What trigger makes a workflow reusable?",
          "What information should a Docker image tag carry?",
          "Why should Terraform apply usually happen after review and merge?"],
         "Wire 06-reusable-caller.yml to call 06-reusable-node-ci.yml."),
        ("Module 9 - Security Best Practices", "Harden workflows before treating them like production infrastructure.", "oidc",
         ["Use least-privilege GITHUB_TOKEN permissions.",
          "Prefer OIDC over long-lived cloud credentials.",
          "Protect .github/ with CODEOWNERS.",
          "Do not use pull_request_target with checkout of untrusted code."],
         ["Which permission is required for OIDC?",
          "Why is pull_request_target dangerous with fork code?",
          "How does CODEOWNERS reduce workflow risk?"],
         "Review the security checklist and fix the intentionally unsafe broken workflow."),
        ("Module 10 - Debugging and Troubleshooting", "Diagnose failed workflows by reading symptoms, logs, permissions, and trigger filters.", None,
         ["Start with the trigger: did the workflow run at all?",
          "Then inspect the failing job and step logs.",
          "Common failures include path filters, missing permissions, cache misses, fork PR secrets, and wrong output syntax.",
          "Use debug logging and workflow commands when normal logs are too thin."],
         ["Workflow did not start. What are the first two fields to inspect?",
          "A dependent job cannot read a file. Which GitHub Actions rule explains this?",
          "A PR from a fork has an empty cloud secret. Is that a bug or security behavior?"],
         "Fix each workflow in labs/broken-workflows and check your answers against the answer key."),
    ]

    for args in lessons:
        story.extend(lesson(*args))

    story += [
        para("Capstone - Production-Style Pipeline", "H1x"),
        para("Build one workflow that feels like a real release path without needing real cloud infrastructure.", "Bodyx"),
        Diagram("dependencies"),
        para("Required behavior", "H2x"),
        para("- Run lint and tests on pull requests and pushes to main.", "Bodyx"),
        para("- Build a Docker image after quality gates pass.", "Bodyx"),
        para("- Upload a build-summary artifact.", "Bodyx"),
        para("- Deploy to staging automatically with an environment label.", "Bodyx"),
        para("- Deploy to production only after the production environment approval gate.", "Bodyx"),
        code(
            """
jobs:
  lint: ...
  test: ...
  build:
    needs: [lint, test]
  deploy-staging:
    needs: build
    environment: staging
  deploy-production:
    needs: deploy-staging
    environment: production
"""
        ),
        callout("Definition of done", "Your final pipeline should be readable, permission-scoped, timeout-protected, and explainable from top to bottom.", "green"),
        PageBreak(),
        para("Answer Key and Explanations", "H1x"),
        para("Use this after attempting the questions. The goal is retrieval first, correction second.", "Bodyx"),
    ]

    answers = [
        ["M1", "Repository -> workflow -> event -> job -> step. Jobs are isolated, so files must be passed explicitly."],
        ["M2", "checkout copies the repo into the runner. npm ci installs exactly from package-lock.json."],
        ["M3", "github.ref_name carries the branch or tag. concurrency prevents overlapping runs, especially deploys."],
        ["M4", "needs gates job order. Step outputs go to GITHUB_OUTPUT and can be promoted to job outputs."],
        ["M5", "uses calls an action; run executes shell. Composite actions package repeated steps."],
        ["M6", "Secrets hold sensitive values; variables hold config. Fork PR secret restrictions are expected security behavior."],
        ["M7", "2 x 3 matrix values create 6 jobs. Cache dependency folders; artifact reports and build outputs."],
        ["M8", "workflow_call makes a reusable workflow. Plan on PR and apply only after merge for IaC review."],
        ["M9", "OIDC needs id-token: write. Protect workflows because pipeline code can deploy production."],
        ["M10", "Check trigger filters first, then job logs, then permissions/data-passing assumptions."],
    ]
    story.append(
        Table(
            answers,
            colWidths=[0.55 * inch, 6.1 * inch],
            style=[
                ("BOX", (0, 0), (-1, -1), 0.6, PALETTE["line"]),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, PALETTE["line"]),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EFF6FF")),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 7.8),
                ("LEADING", (0, 0), (-1, -1), 10),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ],
        )
    )
    story += [
        Spacer(1, 10),
        callout("Next step", "Run the companion labs in order. For each workflow, explain the trigger, permissions, jobs, data movement, and failure mode before checking the solution.", "violet"),
    ]
    return story


def build_pdf():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = BaseDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=44,
        rightMargin=44,
        topMargin=58,
        bottomMargin=48,
        title="GitHub Actions Visual Bootcamp Course",
        author="Codex",
        subject="Two-day visual course with labs",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[frame], onPage=cover_bg),
            PageTemplate(id="body", frames=[frame], onPage=page_bg),
        ]
    )
    story = build_story()
    story.insert(1, NextTemplate("body"))
    doc.build(story)


try:
    from reportlab.platypus import NextPageTemplate as NextTemplate
except ImportError:
    from reportlab.platypus import NextTemplate


if __name__ == "__main__":
    build_pdf()
    print(PDF_PATH)
