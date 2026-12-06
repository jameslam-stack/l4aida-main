#!/usr/bin/env python3
"""Generate formatted Word (.docx) Module Overviews and Lesson Plans from official templates.

Reads `builder.toml` as the single source of truth and clones the official Word templates
in `L4 Data analyst/3.0/Templates and processes/`, preserving 100% of styles, embedded fonts,
headers, footers, images, borders, and table formatting.

When an authored `module-overview.md`, `workshop-1-lesson-plan.md`, or
`workshop-2-lesson-plan.md` exists without template placeholders, its actual sections
and tables (including escaped pipes `\\|` and `<br>` line breaks) are synced into the
corresponding `.docx` artefact; otherwise, it falls back to `builder.toml`.
"""

from __future__ import annotations

import ast
import copy
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUILDER_TOML = ROOT / "builder.toml"
TEMPLATE_OVERVIEW = ROOT / "L4 Data analyst/3.0/Templates and processes/L4 AI&DA - [module name] - Module Overview TEMPLATE.docx"
TEMPLATE_LESSON_PLAN = ROOT / "L4 Data analyst/3.0/Templates and processes/L4 AI&DA_ [module name] - Workshop # - Lesson Plan TEMPLATE.docx"
OUT_ROOT = ROOT / "level4-data-analyst/modules/3.0"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
W = f"{{{W_NS}}}"

KSB_STATEMENTS = {
    "K1": "Legislation and its application to the safe use of data including governance principles to ensure accountability and compliance.",
    "K2": "Organisational data and information security standards, policies and procedures.",
    "K3": "The data life cycle - creation or capture, storage, processing, analysis, modelling, sharing, archiving, destruction.",
    "K4": "Types of internal and external data such as open and public data, administrative data, and research data.",
    "K5": "Organisations data architecture for storing and managing data.",
    "K6": "The differences between structured and unstructured, qualitative and quantitative data.",
    "K7": "Understand the potential impact of AI and automation on different roles and the organisation.",
    "K8": "The different approaches for defining stakeholder requirements for data analysis.",
    "K9": "The different approaches for eliciting data.",
    "K10": "The ethical aspects associated with the use and collation of data.",
    "K11": "Foundational concepts and principles of generative AI, including algorithms, bias, explainability and large language models their capabilities and limitations.",
    "K12": "How prompts influence AI outputs and the role of context, structure, and specificity in prompt design, validation and testing of prompt outputs.",
    "K13": "Combining, transforming and formatting data from different sources.",
    "K14": "Quality risks and methods to mitigate these in data cleansing - handling missing values, duplicates, spelling errors, formulas or code, bias, including when to escalate.",
    "K15": "The differences between classification, regression, clustering, time series and validation of data models such as accuracy and precision.",
    "K16": "Principles of statistical, mathematical and machine learning models to extract insight from datasets.",
    "K17": "Comparisons between inferential and descriptive statistics.",
    "K18": "The principles of descriptive, predictive and prescriptive data analytics.",
    "K19": "Techniques to evaluate and deploy data models.",
    "K20": "Techniques to translate and communicate data results for organisational insight and to meet stakeholder requirements.",
    "K21": "Advantages and disadvantages of monitoring data performance.",
    "K22": "The different data classification including techniques to secure data such as restricted, confidential and highly confidential.",
    "K23": "Principles of Privacy by Design such as: Proactivity and Prevention, Privacy as the Default, Privacy embedded into Design, Full Functionality, End to End Security, Visibility and Transparency, Respect for Privacy.",
    "K24": "The principles of semantic data structures, for example ontologies, taxonomies, entity relationships, and metadata enrichment.",
    "K25": "How semantic structures support natural language understanding in AI systems.",
    "K26": "Knowledge graphs and linked data to support data analysis and terminology for example nodes, edges, and semantic relationships.",
    "K27": "Types of data. How they can be used and held to meet requirements.",
    "K28": "Approaches to maintaining up-to-date knowledge of existing, evolving and emerging technologies and the impact on role.",
    "K29": "Impact of data activities on sustainability for example data storage, processing power, and ESG frameworks.",
    "S1": "Apply organisational data and information security standards, legislation, policies and procedures into data management activities for safe and ethical data management.",
    "S2": "Undertake stakeholder requirements analysis to inform data analytics activities.",
    "S3": "Use data systems securely in line with organisational procedures and legislation including principles of privacy by design.",
    "S4": "Map concepts to semantic entities to improve data management, modelling and analysis for example relationships, hierarchies or linguistics for AI or non-AI use.",
    "S5": "Clarify and validate data sources to be used for accuracy, completeness and consistency.",
    "S6": "Identify and extract data from different sources for data analysis activities.",
    "S7": "Use tools and methods to formulate and utilise data transformation techniques for example Excel, Power BI, Python, conversational analytics and generative AI.",
    "S8": "Use tools and methods to assess data outputs and identify potential risks or limitations.",
    "S9": "Apply techniques to cleanse data such as handling of missing values, duplicates, spelling or formatting errors date and time.",
    "S10": "Collate and or transform data ready for data analysis activities.",
    "S11": "Identify and mitigate quality risks in data sources escalating where required.",
    "S12": "Select and apply data modelling techniques to identify or predict trends or patterns in data for example linear regression, logistic regression, time series, supervised, unsupervised or other computational techniques.",
    "S13": "Test and validate data models to ensure accuracy, consistency and reliability.",
    "S14": "Apply ethical and or human centred analysis principles underpinned by responsible use and governance.",
    "S15": "Translate and communicate technical data results for technical and non-technical audiences.",
    "S16": "Create reports, dashboards or other visualisations to present analytical findings.",
    "S17": "Respond to stakeholder feedback to improve analytical outputs.",
    "S18": "Monitor the performance of data to understand how this meets organisational objectives.",
    "B1": "Acts responsibly advocating for ethical, inclusive and sustainable practice.",
    "B2": "Works independently and collaboratively with technical and non-technical stakeholders.",
    "B3": "Takes responsibility for own learning and development, ensuring work and knowledge keeps pace with technological advances.",
    "B4": "Adaptable to changing contexts for example working on a variety of projects, changes within the organisation or role.",
}


def strip_comment(line: str) -> str:
    in_str = False
    esc = False
    for i, ch in enumerate(line):
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
        elif ch == "#" and not in_str:
            return line[:i].strip()
    return line.strip()


def parse_builder_toml(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    modules = []
    programme = {}
    current_section = None
    current_mod = None
    i = 0
    while i < len(lines):
        line = strip_comment(lines[i])
        i += 1
        if not line:
            continue
        if line == "[[modules]]":
            if current_mod is not None:
                modules.append(current_mod)
            current_mod = {}
            current_section = "module"
            continue
        if line.startswith("[") and line.endswith("]"):
            current_section = line[1:-1].strip()
            continue
        if "=" in line:
            key, val_str = line.split("=", 1)
            key = key.strip()
            val_str = val_str.strip()
            while val_str.startswith("[") and not val_str.endswith("]") and i < len(lines):
                next_line = strip_comment(lines[i])
                i += 1
                if next_line:
                    val_str += " " + next_line
            if current_section not in ("module", "programme"):
                continue
            val = ast.literal_eval(val_str)
            if current_section == "module" and current_mod is not None:
                current_mod[key] = val
            elif current_section == "programme":
                programme[key] = val
    if current_mod is not None:
        modules.append(current_mod)
    return programme, modules


def clean_md_text(text: str) -> str:
    """Strip common Markdown inline formatting for clean Word text."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = text.replace("\\|", "|")
    return text.strip()


def split_md_row(row_line: str) -> list[str]:
    """Split a Markdown table row while respecting escaped pipes `\\|`."""
    sentinel = "\x00PIPE\x00"
    safe = row_line.strip().replace("\\|", sentinel)
    if safe.startswith("|"):
        safe = safe[1:]
    if safe.endswith("|"):
        safe = safe[:-1]
    return [c.replace(sentinel, "|").strip() for c in safe.split("|")]


def parse_md_sections(md_text: str) -> dict[str, str]:
    """Split Markdown by `## ` headings into a dict of heading -> body."""
    sections = {}
    current = "_root"
    buf = []
    for line in md_text.splitlines():
        if line.startswith("## "):
            sections[current] = "\n".join(buf).strip()
            current = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    sections[current] = "\n".join(buf).strip()
    return sections


def parse_first_md_table(section_body: str) -> list[list[str]]:
    """Extract the first Markdown table in a section as a list of rows (excluding separator)."""
    rows = []
    in_table = False
    for line in section_body.splitlines():
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            in_table = True
            cells = split_md_row(s)
            if all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
                continue
            rows.append(cells)
        elif in_table:
            break
    return rows


def cell_to_lines(cell_md: str) -> list[str]:
    """Convert `<br>`-separated Markdown cell content into clean Word paragraph lines."""
    parts = re.split(r"<br\s*/?>", cell_md)
    lines = [clean_md_text(p) for p in parts if clean_md_text(p)]
    return lines or [""]


def register_namespaces(xml_bytes: bytes):
    head = xml_bytes[:4096].decode("utf-8", errors="ignore")
    for prefix, uri in re.findall(r'xmlns:([A-Za-z0-9_]+)="([^"]+)"', head):
        ET.register_namespace(prefix, uri)


def set_paragraph_text(p: ET.Element, text: str):
    ppr = p.find(W + "pPr")
    first_r = p.find(W + "r")
    rpr = first_r.find(W + "rPr") if first_r is not None else None

    for child in list(p):
        if child is not ppr:
            p.remove(child)

    r = ET.SubElement(p, W + "r")
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    t = ET.SubElement(r, W + "t")
    t.set(f"{{{XML_NS}}}space", "preserve")
    t.text = text


def set_cell_lines(tc: ET.Element, lines: list[str]):
    tcpr = tc.find(W + "tcPr")
    proto_p = tc.find(W + "p")
    proto_ppr = copy.deepcopy(proto_p.find(W + "pPr")) if proto_p is not None and proto_p.find(W + "pPr") is not None else None
    proto_r = proto_p.find(W + "r") if proto_p is not None else None
    proto_rpr = copy.deepcopy(proto_r.find(W + "rPr")) if proto_r is not None and proto_r.find(W + "rPr") is not None else None

    for child in list(tc):
        if child is not tcpr:
            tc.remove(child)

    if not lines:
        lines = [""]

    for line in lines:
        p = ET.SubElement(tc, W + "p")
        if proto_ppr is not None:
            p.append(copy.deepcopy(proto_ppr))
        r = ET.SubElement(p, W + "r")
        if proto_rpr is not None:
            r.append(copy.deepcopy(proto_rpr))
        t = ET.SubElement(r, W + "t")
        t.set(f"{{{XML_NS}}}space", "preserve")
        t.text = line


def write_cloned_docx(template_path: Path, out_path: Path, new_doc_xml: bytes):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(template_path, "r") as zin, zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == "word/document.xml":
                zout.writestr(item, new_doc_xml)
            else:
                zout.writestr(item, zin.read(item.filename))


def build_lesson_plan_docx(mod: dict, ws_num: int, out_path: Path, md_path: Path | None = None):
    with zipfile.ZipFile(TEMPLATE_LESSON_PLAN, "r") as z:
        xml_bytes = z.read("word/document.xml")
    register_namespaces(xml_bytes)
    doc = ET.fromstring(xml_bytes)
    body = doc.find(W + "body")
    children = list(body)

    is_hack = mod["type"] == "hackathon"
    session_label = "Hackathon Sprint" if is_hack else f"Workshop {ws_num}"

    # Check if rich authored Markdown exists
    use_md = False
    sections = {}
    if md_path is not None and md_path.exists():
        md_text = md_path.read_text(encoding="utf-8")
        if "[SME to complete" not in md_text and "## Session timings" in md_text:
            sections = parse_md_sections(md_text)
            use_md = True

    set_paragraph_text(children[1], f"{mod['id']}: {mod['title']}")
    set_paragraph_text(children[2], f"Module {mod['order']:02d} {session_label} - Lesson Plan")

    if use_md:
        overview_body = sections.get("Session overview", "")
        paras = [
            clean_md_text(p)
            for p in overview_body.split("\n\n")
            if p.strip() and not p.strip().startswith("|")
        ]
        if paras:
            set_paragraph_text(children[3], paras[0])
        if len(paras) > 1:
            set_paragraph_text(children[5], paras[1])

        # LO table [16]
        lo_sec = sections.get("Learning objectives, learner outcomes, and KSB mapping", "")
        lo_table_rows = parse_first_md_table(lo_sec)
        lo_tbl = children[16]
        lo_rows = lo_tbl.findall(W + "tr")
        data_rows = lo_table_rows[1:] if len(lo_table_rows) > 1 else []
        for idx in range(2, len(lo_rows)):
            cells = lo_rows[idx].findall(W + "tc")
            d_idx = idx - 2
            if d_idx < len(data_rows):
                r = data_rows[d_idx]
                set_cell_lines(cells[0], [clean_md_text(r[0])])
                set_cell_lines(cells[1], [clean_md_text(r[1])])
                set_cell_lines(cells[2], [clean_md_text(r[2])])
            else:
                set_cell_lines(cells[0], [""])
                set_cell_lines(cells[1], [""])
                set_cell_lines(cells[2], [""])

        # Timing table [24]
        timing_sec = sections.get("Session timings (180 minutes)", "")
        t_md_rows = parse_first_md_table(timing_sec)
        t_data = t_md_rows[1:] if len(t_md_rows) > 1 else []
        timing_tbl = children[24]
        t_rows = timing_tbl.findall(W + "tr")
        for r_i in range(1, len(t_rows)):
            cells = t_rows[r_i].findall(W + "tc")
            d_i = r_i - 1
            if d_i < len(t_data):
                row = t_data[d_i]
                set_cell_lines(cells[0], cell_to_lines(row[0]))
                set_cell_lines(cells[1], cell_to_lines(row[1]))
                timing_parts = clean_md_text(row[2]).split()
                set_cell_lines(cells[2], timing_parts if timing_parts else [clean_md_text(row[2])])
    else:
        pre = ", ".join(mod.get("pre_modules", [])) or "Programme Launch"
        req_tools = ", ".join(mod.get("tech_stack_required", []))
        opt_tools = ", ".join(mod.get("tech_stack_optional", []))
        set_paragraph_text(
            children[3],
            f"The workshop is a 3 hour session focused on {mod['title']}. It is {session_label} in this module and builds directly on {pre}. "
            f"Required tools: {req_tools}. Optional tools: {opt_tools}."
        )
        proj_hint = mod.get("project_ideas", ["a realistic workplace analytics task"])[0]
        set_paragraph_text(
            children[5],
            f"The case study running throughout grounds learners in a realistic workplace scenario aligned to: {proj_hint}"
        )

        lo_tbl = children[16]
        lo_rows = lo_tbl.findall(W + "tr")
        outcomes = mod["outcomes"]
        ksbs = mod["ksbs"]
        for idx in range(2, len(lo_rows)):
            cells = lo_rows[idx].findall(W + "tc")
            o_idx = idx - 2
            if o_idx < len(outcomes):
                outcome = outcomes[o_idx]
                obj = f"Demonstrate and apply: {outcome[0].lower() + outcome[1:]}"
                ksb_slice = ", ".join(ksbs[o_idx : o_idx + 2] or ksbs[:2])
                set_cell_lines(cells[0], [obj])
                set_cell_lines(cells[1], [outcome])
                set_cell_lines(cells[2], [ksb_slice])
            else:
                set_cell_lines(cells[0], [""])
                set_cell_lines(cells[1], [""])
                set_cell_lines(cells[2], [""])

        timing_tbl = children[24]
        t_rows = timing_tbl.findall(W + "tr")
        timings = [
            ("15m", "(0h15m)"), ("25m", "(0h40m)"), ("20m", "(1h00m)"),
            ("15m", "(1h15m)"), ("15m", "(1h30m)"), ("10m", "(1h40m)"),
            ("45m", "(2h25m)"), ("20m", "(2h45m)"), ("5m", "(2h50m)"),
            ("5m", "(2h55m)"), ("5m", "(3h00m)"),
        ]
        for r_i, (dur, cum) in enumerate(timings, start=1):
            if r_i < len(t_rows):
                cells = t_rows[r_i].findall(W + "tc")
                set_cell_lines(cells[2], [dur, cum])

    new_xml = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
    write_cloned_docx(TEMPLATE_LESSON_PLAN, out_path, new_xml)


def build_module_overview_docx(mod: dict, out_path: Path, md_path: Path | None = None):
    with zipfile.ZipFile(TEMPLATE_OVERVIEW, "r") as z:
        xml_bytes = z.read("word/document.xml")
    register_namespaces(xml_bytes)
    doc = ET.fromstring(xml_bytes)
    body = doc.find(W + "body")
    children = list(body)

    use_md = False
    sections = {}
    if md_path is not None and md_path.exists():
        md_text = md_path.read_text(encoding="utf-8")
        if "[SME to complete" not in md_text and "## Module summary" in md_text:
            sections = parse_md_sections(md_text)
            use_md = True

    set_paragraph_text(children[1], f"{mod['id']}: {mod['title']}")

    if use_md:
        # Summary outcomes
        sum_lines = [
            clean_md_text(l[2:])
            for l in sections.get("Module summary", "").splitlines()
            if l.strip().startswith("- ")
        ]
        set_paragraph_text(
            children[3],
            f"In {mod['title']}, you will be able to: " + "; ".join(s.rstrip(".") for s in sum_lines) + "."
        )
        why_txt = clean_md_text(sections.get("Why this module matters", ""))
        set_paragraph_text(children[5], f"WHY: {why_txt}")
        kc_lines = [
            clean_md_text(l)
            for l in sections.get("Key concepts", "").splitlines()
            if re.match(r"^\d+\.\s+", l.strip())
        ]
        set_paragraph_text(children[7], "Key concepts: " + " | ".join(kc_lines))

        # Pre/Post/Related [19]
        rel_rows = parse_first_md_table(sections.get("Pre-module, post-module, and related modules touchpoints", ""))
        if len(rel_rows) > 1:
            rel_cells = children[19].findall(W + "tr")[1].findall(W + "tc")
            set_cell_lines(rel_cells[0], [clean_md_text(rel_rows[1][0])])
            set_cell_lines(rel_cells[1], [clean_md_text(rel_rows[1][1])])
            set_cell_lines(rel_cells[2], [clean_md_text(rel_rows[1][2])])

        # Module KSBs [22], [23]
        ksb_lines = [
            clean_md_text(l[2:])
            for l in sections.get("Module KSBs", "").splitlines()
            if l.strip().startswith("- ")
        ]
        set_paragraph_text(children[22], ksb_lines[0] if ksb_lines else "")
        set_paragraph_text(children[23], " | ".join(ksb_lines[1:]) if len(ksb_lines) > 1 else "")

        # LO tables [26], [29], [32], [36], [39], [43]
        lo_rows = parse_first_md_table(sections.get("Learning objectives and outcomes", ""))
        lo_data = lo_rows[1:] if len(lo_rows) > 1 else []
        for tbl_idx in (26, 29, 32, 36, 39, 43):
            tbl = children[tbl_idx]
            rows = tbl.findall(W + "tr")
            for r_i in range(1, len(rows)):
                cells = rows[r_i].findall(W + "tc")
                d_i = r_i - 1
                if d_i < len(lo_data):
                    set_cell_lines(cells[0], [clean_md_text(lo_data[d_i][1])])
                    set_cell_lines(cells[1], [clean_md_text(lo_data[d_i][2])])
                    set_cell_lines(cells[2], [clean_md_text(lo_data[d_i][3])])
                else:
                    set_cell_lines(cells[0], [""])
                    set_cell_lines(cells[1], [""])
                    set_cell_lines(cells[2], [""])

        # Section / Activities [47]
        dear_sec = sections.get("DEAR model section breakdown", "")
        act_rows_md = parse_first_md_table(dear_sec)
        act_data = act_rows_md[1:] if len(act_rows_md) > 1 else []
        act_tbl = children[47]
        act_rows = act_tbl.findall(W + "tr")
        for r_i in range(1, len(act_rows)):
            d_i = r_i - 1
            if d_i < len(act_data):
                cells = act_rows[r_i].findall(W + "tc")
                set_cell_lines(cells[0], [clean_md_text(act_data[d_i][0]), f"[{clean_md_text(act_data[d_i][1])}]"])
                set_cell_lines(cells[1], [clean_md_text(act_data[d_i][3])])

        # Technical requirements [62]-[66]
        tech_sec = sections.get("Technical requirements, Python libraries, and whitelisted URLs", "")
        tech_bullets = [
            clean_md_text(l[2:])
            for l in tech_sec.splitlines()
            if l.strip().startswith("- ")
        ]
        for idx, p_idx in enumerate(range(62, 67)):
            set_paragraph_text(children[p_idx], tech_bullets[idx] if idx < len(tech_bullets) else "")

        # Version control [93]
        vc_rows_md = parse_first_md_table(sections.get("Version control", ""))
        if len(vc_rows_md) > 1:
            vc_cells = children[93].findall(W + "tr")[1].findall(W + "tc")
            last_vc = vc_rows_md[-1]
            set_cell_lines(vc_cells[0], [clean_md_text(last_vc[0])])
            set_cell_lines(vc_cells[1], [clean_md_text(last_vc[1])])
            set_cell_lines(vc_cells[2], [clean_md_text(last_vc[2])])
            set_cell_lines(vc_cells[3], [clean_md_text(last_vc[3])])
    else:
        pre = ", ".join(mod.get("pre_modules", [])) or "Programme Launch"
        post = ", ".join(mod.get("post_modules", [])) or "End-Point Assessment"
        outcomes = mod["outcomes"]
        ksbs = mod["ksbs"]
        intent_str = " ".join(mod.get("intent_notes", [])) or "Aligned to ST0118 v1.2 (Draft Jan 2026) and DEAR model."

        set_paragraph_text(
            children[3],
            f"In {mod['title']}, you will be able to: " + "; ".join(o.rstrip(".") for o in outcomes) + "."
        )
        set_paragraph_text(children[5], f"WHY: {intent_str}")
        set_paragraph_text(
            children[7],
            f"Key concepts: Core themes for {mod['title']} covering {', '.join(ksbs[:4])} and practical AI verification."
        )

        rel_rows = children[19].findall(W + "tr")
        rel_cells = rel_rows[1].findall(W + "tc")
        set_cell_lines(rel_cells[0], [pre])
        set_cell_lines(rel_cells[1], [post])
        set_cell_lines(rel_cells[2], [f"Builds on {pre} and prepares learners for {post}."])

        ksb_lines = [f"{k}: {KSB_STATEMENTS.get(k, '')}" for k in ksbs]
        set_paragraph_text(children[22], ksb_lines[0] if ksb_lines else "")
        set_paragraph_text(children[23], " | ".join(ksb_lines[1:]) if len(ksb_lines) > 1 else "")

        for tbl_idx in (26, 29, 32, 36, 39, 43):
            tbl = children[tbl_idx]
            rows = tbl.findall(W + "tr")
            for r_i in range(1, len(rows)):
                cells = rows[r_i].findall(W + "tc")
                o_idx = r_i - 1
                if o_idx < len(outcomes):
                    o = outcomes[o_idx]
                    set_cell_lines(cells[0], [f"Develop capability to {o[0].lower() + o[1:]}"])
                    set_cell_lines(cells[1], [o])
                    set_cell_lines(cells[2], [", ".join(ksbs[o_idx : o_idx + 2] or ksbs[:2])])
                else:
                    set_cell_lines(cells[0], [""])
                    set_cell_lines(cells[1], [""])
                    set_cell_lines(cells[2], [""])

        act_tbl = children[47]
        act_rows = act_tbl.findall(W + "tr")
        proj_lines = mod.get("project_ideas", ["Workplace project aligned to module outcomes."])
        if len(act_rows) >= 8:
            set_cell_lines(act_rows[1].findall(W + "tc")[0], ["E-Learning Handbook", "[4 hrs]"])
            set_cell_lines(act_rows[2].findall(W + "tc")[0], ["Workshop 1", "[3 hrs]"])
            set_cell_lines(act_rows[3].findall(W + "tc")[0], ["Practice Activity 1", "[3 hrs]"])
            set_cell_lines(act_rows[4].findall(W + "tc")[0], ["Workshop 2", "[3 hrs]"])
            set_cell_lines(act_rows[5].findall(W + "tc")[0], ["Practice Activity 2", "[3 hrs]"])
            set_cell_lines(act_rows[6].findall(W + "tc")[0], ["EOM Assessment", "[0.5 hrs]"])
            set_cell_lines(act_rows[6].findall(W + "tc")[1], ["15-20 scenario-based MCQs aligned to Bloom's taxonomy."])
            set_cell_lines(act_rows[7].findall(W + "tc")[0], ["Work based project", "[8 hrs]"])
            set_cell_lines(act_rows[7].findall(W + "tc")[1], proj_lines)

        req = ", ".join(mod.get("tech_stack_required", []))
        opt = ", ".join(mod.get("tech_stack_optional", []))
        set_paragraph_text(children[62], f"[Required] {req}")
        set_paragraph_text(children[63], f"[Optional] {opt}")
        set_paragraph_text(children[64], "Virtual Machine (VM) environment with approved package access.")
        set_paragraph_text(children[65], "")
        set_paragraph_text(children[66], "")

        vc_rows = children[93].findall(W + "tr")
        vc_cells = vc_rows[1].findall(W + "tc")
        set_cell_lines(vc_cells[0], ["2026-12-02"])
        set_cell_lines(vc_cells[1], ["Courseware Builder"])
        set_cell_lines(vc_cells[2], [f"Generated 3.0 {mod['id']} template from builder.toml"])
        set_cell_lines(vc_cells[3], ["1.0"])

    new_xml = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
    write_cloned_docx(TEMPLATE_OVERVIEW, out_path, new_xml)


def main():
    programme, modules = parse_builder_toml(BUILDER_TOML)
    print(f"Building Word (.docx) courseware for {programme.get('title')} ({len(modules)} modules)...")
    total = 0
    for mod in modules:
        mod_dir = OUT_ROOT / mod["slug"]
        build_module_overview_docx(mod, mod_dir / "module-overview.docx", mod_dir / "module-overview.md")
        total += 1
        if mod["type"] == "hackathon":
            build_lesson_plan_docx(mod, 1, mod_dir / "lesson-plan.docx", mod_dir / "lesson-plan.md")
            total += 1
        else:
            build_lesson_plan_docx(mod, 1, mod_dir / "workshop-1-lesson-plan.docx", mod_dir / "workshop-1-lesson-plan.md")
            build_lesson_plan_docx(mod, 2, mod_dir / "workshop-2-lesson-plan.docx", mod_dir / "workshop-2-lesson-plan.md")
            total += 2
        print(f"  {mod['id']} ({mod['slug']}): Word templates built")
    print(f"Done. Generated {total} formatted .docx files.")


if __name__ == "__main__":
    main()
