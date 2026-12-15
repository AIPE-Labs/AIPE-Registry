#!/usr/bin/env python3
"""The converter design flow as one self-contained SVG (generated/flow.svg).

Which capability is a step, what a step draws on, what is shared and what frames the flow all come from the
manifests (see flow_parts). The short labels and the external engines are not in the manifests; they come from
the reviewed overlay sources/diagram.yaml, which must cover every capability the picture shows and nothing
else. The output has no date and no machine path; every text taken from a manifest or the overlay is escaped.

Widths are estimated from character counts (there are no font metrics here), with margins that held for the
fonts GitHub uses. A label that would not fit its box stops the build instead of overflowing.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from registry import GROUPS, ROOT, RegistryError, group_of, read_yaml

OVERLAY = ROOT / "sources/diagram.yaml"
SHARED_TYPES = ("standard", "registry", "skill_collection")
DATA_TYPE = "database"
MAX_STEPS = 7
MAX_BELOW = 2                 # boxes under one step
LABEL_MAX = 22                # characters of a short label
SHARED_MAX = 32               # characters of a shared capability's label (wider boxes)
NOTE_MAX = 80                 # characters of the frame's note

LIGHT = dict(panel="#f6f8fa", panel_line="#d1d9e0", ink="#1f2328", muted="#59636e",
             tool="#ffffff", tool_line="#0969da", accent="#0969da",
             data="#ddf4ff", data_line="#54aeff",
             engine="#f6f8fa", engine_line="#818b98",
             slab="#ffffff", slab_line="#d1d9e0", wire="#59636e")
DARK = dict(panel="#151b23", panel_line="#3d444d", ink="#f0f6fc", muted="#9198a1",
            tool="#0d1117", tool_line="#4493f8", accent="#4493f8",
            data="#0c2d6b", data_line="#1f6feb",
            engine="#151b23", engine_line="#656c76",
            slab="#0d1117", slab_line="#3d444d", wire="#9198a1")
LEGEND = (("tool", "AIPE tool"), ("data", "AIPE open data"), ("engine", "open-source engine it drives"))

W = 1040
MARGIN = 12                   # outside the panels
PAD = 24                      # inside a panel
GAP = 24.0                    # between boxes of a row
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
NAME_PX, TEXT_PX, SMALL_PX = 7.6, 6.0, 5.6    # estimated advance per character at 14 px bold, 12 px, 11 px


def load_overlay(path=OVERLAY):
    """The labels file that lives next to the source list. A missing file is an error, not an empty overlay."""
    if not Path(path).is_file():
        raise RegistryError(f"{Path(path).name}: the diagram labels file is missing next to the source list")
    document = read_yaml(path)
    if not isinstance(document, dict) or not isinstance(document.get("labels"), dict):
        raise RegistryError(f"{path.name}: expected a mapping with a 'labels' mapping")
    return document["labels"]


def flow_parts(payload, provenance=None, overlay=None):
    """Sort the design-flow capabilities into roles and order the steps. Everything here is manifest data,
    except that the overlay may mark a capability as data when its manifest type does not say so.

    shared  type standard, registry or skill_collection: used at every step, drawn without arrows.
    frame   a capability that declares a dependency on more than half of the remaining ones: it runs them.
            The schema has no type or field for this; the dependency count stands in for it.
    data    type database, or `role: data` in the overlay. Not a step: drawn under the steps that draw on it.
    steps   the rest, in a topological order of their next-step links (ties by id).

    A step draws on a data capability when it declares a dependency on it, or when the data capability names
    the step as a next step. Links are tasks[].next among steps without duplicates; a link is dropped when two
    or more other links lead the same way (transitive reduction). A cycle among the steps has no order and is
    an error.
    """
    provenance, overlay = provenance or {}, overlay or {}
    flow = [m for m in payload["capabilities"] if group_of(provenance.get(m["id"])) == GROUPS[0]]
    shared = [m for m in flow if m["type"] in SHARED_TYPES]
    rest = [m for m in flow if m["type"] not in SHARED_TYPES]
    ids = {m["id"] for m in rest}
    frames = [m for m in rest if 2 * len({d["id"] for d in m["dependencies"]} & (ids - {m["id"]})) > len(ids) - 1]
    rest = [m for m in rest if m not in frames]
    data = [m for m in rest if m["type"] == DATA_TYPE or (overlay.get(m["id"]) or {}).get("role") == "data"]
    steps = [m for m in rest if m not in data]
    step_ids, data_ids = {m["id"] for m in steps}, {m["id"] for m in data}

    def nexts(m):
        return {target for task in m.get("tasks", []) for target in task.get("next", [])}

    links = sorted({(m["id"], target) for m in steps for target in nexts(m) if target in step_ids and target != m["id"]})
    following = {ident: sorted(b for a, b in links if a == ident) for ident in step_ids}

    def reaches(start, goal, skip, seen):
        for nxt in following[start]:
            if (start, nxt) == skip or nxt in seen:
                continue
            if nxt == goal or reaches(nxt, goal, skip, seen | {nxt}):
                return True
        return False

    if any(reaches(ident, ident, None, set()) for ident in step_ids):
        raise RegistryError("design-flow diagram: the declared next steps form a cycle, so the steps have no order")
    reduced = [link for link in links if not reaches(link[0], link[1], link, {link[0]})]
    order, left = [], set(step_ids)
    while left:                                   # Kahn's algorithm; the smallest id first among the ready ones
        ready = sorted(ident for ident in left if not any(a in left for a, b in reduced if b == ident))
        order.append(ready[0])
        left.discard(ready[0])
    by_id = {m["id"]: m for m in steps}
    draws_on = {ident: sorted({d["id"] for d in by_id[ident]["dependencies"] if d["id"] in data_ids}
                              | {m["id"] for m in data if ident in nexts(m)}) for ident in step_ids}
    return {"shared": shared, "frames": frames, "data": data, "steps": [by_id[ident] for ident in order],
            "links": reduced, "all_links": links, "draws_on": draws_on}


def check_overlay(parts, overlay):
    """Both directions: everything the picture shows is labelled, and every label names something it shows."""
    shown = {m["id"]: role for role in ("shared", "frames", "data", "steps") for m in parts[role]}
    problems = [f"{ident} has no entry" for ident in sorted(shown) if ident not in overlay]
    for ident, entry in sorted(overlay.items()):
        if ident not in shown:
            problems.append(f"{ident} is not a capability of the design flow")
            continue
        if not isinstance(entry, dict) or set(entry) - {"label", "engine", "role"}:
            problems.append(f"{ident}: allowed keys are label, engine and role")
            continue
        limit = {"frames": NOTE_MAX, "shared": SHARED_MAX}.get(shown[ident], LABEL_MAX)
        if not isinstance(entry.get("label"), str) or not 1 <= len(entry["label"]) <= limit:
            problems.append(f"{ident}: label must be 1 to {limit} characters")
        if "role" in entry and entry["role"] != "data":
            problems.append(f"{ident}: the only role the overlay may set is data")
        if "engine" in entry:
            engine = entry["engine"]
            if shown[ident] != "steps":
                problems.append(f"{ident}: only a step drives an engine")
            elif not isinstance(engine, dict) or set(engine) != {"name", "label"} or not all(
                    isinstance(engine[key], str) and 1 <= len(engine[key]) <= LABEL_MAX for key in ("name", "label")):
                problems.append(f"{ident}: engine needs name and label, 1 to {LABEL_MAX} characters each")
    if problems:
        raise RegistryError("sources/diagram.yaml: " + "; ".join(problems))


def short_name(manifest):
    """The manifest's name without the family prefix every capability carries."""
    name = " ".join(str(manifest["name"]).split())
    return name[5:] if name.startswith("AIPE ") and len(name) > 5 else name


def wrap(text, width, lines=2):
    """Greedy word wrap to at most `lines` lines of `width` characters; an error when the text does not fit."""
    out, current = [], ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > width:
            out.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    out.append(current)
    if len(out) > lines or any(len(line) > width for line in out):
        raise RegistryError(f"design-flow diagram: '{text}' does not fit {lines} lines of {width} characters")
    return out


def flow_svg(payload, provenance=None, overlay=None):
    overlay = load_overlay() if overlay is None else overlay
    parts = flow_parts(payload, provenance, overlay)
    check_overlay(parts, overlay)
    steps, n = parts["steps"], len(parts["steps"])
    if n > MAX_STEPS:
        raise RegistryError(f"design-flow diagram: {n} steps; the layout supports at most {MAX_STEPS}")
    names = {m["id"]: short_name(m) for role in ("shared", "frames", "data", "steps") for m in parts[role]}

    x0, x1 = MARGIN + PAD, W - MARGIN - PAD
    bw = (x1 - x0 - GAP * (max(n, 1) - 1)) / max(n, 1)
    xs = [x0 + i * (bw + GAP) for i in range(n)]

    def fits(text, per_char, width=None):
        if len(text) * per_char > (bw if width is None else width) - 8:
            raise RegistryError(f"design-flow diagram: '{text}' is too long for its box with {n} steps")
        return text

    step_names = [wrap(names[m["id"]], int((bw - 8) / NAME_PX)) for m in steps]
    below = []                                    # per step: (kind, name lines, label)
    for m in steps:
        boxes = [("data", wrap(names[ident], int((bw - 12) / 8.0)), fits(overlay[ident]["label"], SMALL_PX))
                 for ident in parts["draws_on"][m["id"]]]
        if "engine" in overlay[m["id"]]:
            engine = overlay[m["id"]]["engine"]
            boxes.append(("engine", [fits(engine["name"], 7.0)], fits(engine["label"], SMALL_PX)))
        if len(boxes) > MAX_BELOW:
            raise RegistryError(f"design-flow diagram: {m['id']} draws on {len(boxes)} things; the layout supports {MAX_BELOW}")
        below.append(boxes)
    rows = max((len(boxes) for boxes in below), default=0)

    y_frame = MARGIN
    y_head = y_frame + 34                         # baseline of the frame title
    y_tool = y_frame + 58
    h_tool = 72 + 16 * (max((len(lines) for lines in step_names), default=1) - 1)
    h_on, on_gap = 60, 12
    y_on = y_tool + h_tool + 30
    y_leg = (y_on + rows * h_on + (rows - 1) * on_gap + 30) if rows else y_tool + h_tool + 30   # baseline of the legend
    y_frame_end = y_leg + 18
    y_shared = y_frame_end + 14
    y_slab, h_slab = y_shared + 44, 46
    y_shared_end = (y_slab + h_slab + PAD - 4) if parts["shared"] else y_frame_end
    height = y_shared_end + MARGIN

    frame_title = " and ".join(" ".join(str(m["name"]).split()) for m in parts["frames"]) or "Design flow"
    frame_note = "; ".join(overlay[m["id"]]["label"] for m in parts["frames"])
    fits(frame_title, 9.5, (x1 - x0) / 2)
    fits(frame_note, TEXT_PX, (x1 - x0) - len(frame_title) * 9.5 - 16)

    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height:.0f}" width="{W}" height="{height:.0f}" '
      f'role="img" aria-labelledby="t d" font-family="{FONT}">')
    a('<title id="t">AIPE design flow</title>')
    described = f"{frame_title} {frame_note}".strip() + ": " + ", ".join(names[m["id"]] for m in steps) + "."
    if parts["shared"]:
        described += " Shared by every step: " + ", ".join(names[m["id"]] for m in parts["shared"]) + "."
    a(f'<desc id="d">{escape(described)}</desc>')

    def css(c):
        return "".join(f".{k}{{{v}}}" for k, v in {
            "panel": f"fill:{c['panel']};stroke:{c['panel_line']}",
            "ink": f"fill:{c['ink']}", "muted": f"fill:{c['muted']}", "accent": f"fill:{c['accent']}",
            "tool": f"fill:{c['tool']};stroke:{c['tool_line']}",
            "data": f"fill:{c['data']};stroke:{c['data_line']}",
            "engine": f"fill:{c['engine']};stroke:{c['engine_line']}",
            "slab": f"fill:{c['slab']};stroke:{c['slab_line']}",
            "wire": f"stroke:{c['wire']}", "head": f"fill:{c['wire']}",
        }.items())
    a(f'<style>{css(LIGHT)}@media (prefers-color-scheme: dark){{{css(DARK)}}}'
      'text{text-anchor:middle}.l{text-anchor:start}.r{text-anchor:end}'
      '.h{font-size:17px;font-weight:600}.n{font-size:14px;font-weight:600}'
      '.s{font-size:12px}.b{font-size:12px;font-weight:600}.t{font-size:11px}'
      '.k{font-size:11px;font-weight:600;letter-spacing:.08em}.num{font-size:11px;font-weight:600}'
      'rect{stroke-width:1.25}.wire{stroke-width:1.5;fill:none}.engine{stroke-dasharray:4 3}</style>')

    # the frame: the capability that runs the steps
    a(f'<rect class="panel" x="{MARGIN}" y="{y_frame}" width="{W - 2 * MARGIN}" height="{y_frame_end - y_frame}" rx="12"/>')
    a(f'<text class="h ink l" x="{x0}" y="{y_head}">{escape(frame_title)}</text>')
    if frame_note:
        a(f'<text class="s muted r" x="{x1}" y="{y_head}">{escape(frame_note)}</text>')

    links = set(parts["links"])
    for i, m in enumerate(steps):
        x, cx = xs[i], xs[i] + bw / 2
        if below[i]:                              # connector from the step down to what it draws on
            bottom = y_on + (len(below[i]) - 1) * (h_on + on_gap)
            a(f'<line class="wire" x1="{cx:.1f}" y1="{y_tool + h_tool}" x2="{cx:.1f}" y2="{bottom}"/>')
        a(f'<rect class="tool" x="{x:.1f}" y="{y_tool}" width="{bw:.1f}" height="{h_tool}" rx="8"/>')
        a(f'<text class="num accent l" x="{x + 11:.1f}" y="{y_tool + 19}">{i + 1}</text>')
        ty = y_tool + 38
        for line in step_names[i]:
            a(f'<text class="n ink" x="{cx:.1f}" y="{ty}">{escape(line)}</text>')
            ty += 16
        a(f'<text class="s muted" x="{cx:.1f}" y="{ty + 2}">{escape(fits(overlay[m["id"]]["label"], TEXT_PX))}</text>')
        if i < n - 1 and (m["id"], steps[i + 1]["id"]) in links:      # an arrow only where the link is declared
            ax0, ax1, ay = x + bw + 4, xs[i + 1] - 4, y_tool + h_tool / 2
            a(f'<line class="wire" x1="{ax0:.1f}" y1="{ay:.0f}" x2="{ax1 - 6:.1f}" y2="{ay:.0f}"/>')
            a(f'<path class="head" d="M{ax1:.1f} {ay:.0f} l-8 -4.5 v9 z"/>')
        for row, (kind, lines, label) in enumerate(below[i]):
            y = y_on + row * (h_on + on_gap)
            a(f'<rect class="{kind}" x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{h_on}" rx="{22 if kind == "data" else 8}"/>')
            ty = y + (h_on - (len(lines) * 16 + 15)) / 2 + 13
            for line in lines:
                a(f'<text class="b ink" x="{cx:.1f}" y="{ty:.1f}">{escape(line)}</text>')
                ty += 16
            a(f'<text class="t muted" x="{cx:.1f}" y="{ty:.1f}">{escape(label)}</text>')

    lx = x1                                       # legend, right-aligned inside the frame; only the kinds drawn
    drawn = {"tool"} | {kind for boxes in below for kind, _, _ in boxes}
    for kind, label in reversed([item for item in LEGEND if item[0] in drawn]):
        lx -= len(label) * 5.5
        a(f'<text class="t muted l" x="{lx:.1f}" y="{y_leg}">{escape(label)}</text>')
        lx -= 24
        a(f'<rect class="{kind}" x="{lx:.1f}" y="{y_leg - 10}" width="18" height="12" rx="{6 if kind == "data" else 3}"/>')
        lx -= 18

    if parts["shared"]:
        a(f'<rect class="panel" x="{MARGIN}" y="{y_shared}" width="{W - 2 * MARGIN}" height="{y_shared_end - y_shared}" rx="12"/>')
        a(f'<text class="k muted l" x="{x0}" y="{y_shared + 27}">SHARED BY EVERY STEP</text>')
        count = len(parts["shared"])
        sw = (x1 - x0 - GAP * (count - 1)) / count
        for j, m in enumerate(parts["shared"]):
            sx, name, label = x0 + j * (sw + GAP), names[m["id"]], overlay[m["id"]]["label"]
            if len(name) * NAME_PX + 10 + len(label) * TEXT_PX > sw - 16:
                raise RegistryError(f"design-flow diagram: '{name}' and its label are too long for {count} shared boxes")
            a(f'<rect class="slab" x="{sx:.1f}" y="{y_slab}" width="{sw:.1f}" height="{h_slab}" rx="8"/>')
            a(f'<text x="{sx + sw / 2:.1f}" y="{y_slab + 28}"><tspan class="n ink">{escape(name)}</tspan>'
              f'<tspan class="s muted" dx="10">{escape(label)}</tspan></text>')
    a('</svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    import sys

    from registry import discover, document

    entries = discover()
    sys.stdout.write(flow_svg(document(entries), {e["manifest"]["id"]: e["provenance"] for e in entries}))
