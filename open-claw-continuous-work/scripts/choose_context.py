"""Work settings for macOS and Linux. The picker never starts a task."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PANEL = json.loads((HERE / "settings.json").read_text(encoding="utf-8"))
FIELDS = ("work", "mode", "report", "time")
NUMBERS = ("save_at", "compact_at", "after", "minutes")
PREFS = Path.home() / ".config" / "open-claw-continuous-work" / "preferences.json"


def valid(settings):
    if not isinstance(settings, dict) or set(settings) != set(FIELDS + NUMBERS):
        return False
    for key in FIELDS:
        if key == "time" and settings[key] == "minutes":
            continue
        if settings[key] not in PANEL[key] or settings[key] in ("custom", "check"):
            return False
    if not all(type(settings[k]) is int for k in NUMBERS):
        return False
    minutes = settings["minutes"]
    return (0 < settings["save_at"] < settings["compact_at"] < 85
            and 1 <= settings["after"] <= 2147483647
            and ((settings["time"] == "until_done" and minutes == 0)
                 or (settings["time"] == "hour" and minutes == 60)
                 or (settings["time"] == "minutes" and 1 <= minutes <= 2147483647)))


def read_saved():
    try:
        if PREFS.is_symlink() or PREFS.stat().st_size > 4096:
            return None
        data = json.loads(PREFS.read_text(encoding="utf-8-sig"))
        return data if valid(data) else None
    except (OSError, ValueError):
        return None


def save(settings):
    if not valid(settings):
        raise ValueError("Incomplete choices")
    PREFS.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    temp = tempfile.NamedTemporaryFile(mode="w", dir=PREFS.parent, delete=False)
    try:
        with temp:
            json.dump(settings, temp)
        os.replace(temp.name, PREFS)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def mac_dialog(text):
    result = subprocess.run(
        ["/usr/bin/osascript", "-l", "JavaScript", str(HERE / "mac_panel.js"),
         json.dumps(text, ensure_ascii=False)], capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def tk_dialog(text):
    import tkinter as tk
    from tkinter import ttk
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        raise RuntimeError("Desktop unavailable") from exc
    root.title(text["title"])
    box = ttk.Frame(root, padding=20)
    box.pack(fill="both", expand=True)
    ttk.Label(box, text=text["hint"], wraplength=410).pack(anchor="w", pady=(0, 8))
    controls = []
    for field, question, initial in zip(FIELDS, text["questions"], text["initial"]):
        ttk.Label(box, text=question).pack(anchor="w", pady=(8, 2))
        widget = ttk.Combobox(box, values=text[field], state="readonly", width=46)
        widget.current(initial)
        widget.pack(fill="x")
        controls.append(widget)
    remember = tk.BooleanVar(root, value=False)
    ttk.Checkbutton(box, text=text["remember"], variable=remember).pack(anchor="w", pady=16)
    result = None

    def confirm():
        nonlocal result
        result = {"indices": [c.current() for c in controls], "remember": remember.get()}
        root.destroy()

    ttk.Button(box, text=text["start"], command=confirm).pack(side="right")
    ttk.Button(box, text=text["cancel"], command=root.destroy).pack(side="right", padx=8)
    root.bind("<Escape>", lambda event: root.destroy())
    root.mainloop()
    return result


def selected(settings, source):
    return {"status": "selected", "source": source, **settings}


def panel_text(lang, handoff, saved=None):
    # Only the current agent can inspect its chat tools. Never cache this result.
    text = dict(PANEL[lang])
    text["questions"] = list(text["questions"])
    text["questions"][1] += " · " + text["capability"][handoff]
    text["initial"] = [0] * len(FIELDS)
    if saved:
        custom = (saved["save_at"], saved["compact_at"], saved["after"]) != (60, 75, 3)
        for i, field in enumerate(FIELDS):
            value = saved[field]
            if (field == "time" and value == "minutes") or (field == "mode" and custom and value != "current"):
                value = "custom"
            text["initial"][i] = PANEL[field].index(value)
    return text


def consume(choice, preview=False, handoff="unknown"):
    if choice is None:
        return {"status": "cancelled"}
    indices = choice["indices"]
    if len(indices) != 4 or type(choice["remember"]) is not bool:
        raise ValueError("Invalid form")
    values = {}
    for key, i in zip(FIELDS, indices):
        if type(i) is not int or not 0 <= i < len(PANEL[key]):
            raise ValueError("Invalid selection")
        values[key] = PANEL[key][i]
    values.update(save_at=60, compact_at=75, after=3,
                  minutes=60 if values["time"] == "hour" else 0)
    remember = choice["remember"] and not preview
    if preview:
        return {"status": "preview", **values}
    if values["mode"] == "check":
        return {"status": "check_requested", "handoff": handoff, "remember": remember, **values}
    if "custom" in values.values():
        return {"status": "needs_input", "remember": remember, **values}
    result = selected(values, "dialog")
    if remember:
        try:
            save(values)
            result["saved"] = True
        except OSError:
            result["saved"] = False
    return result


def handle(args):
    if args.action == "reset":
        PREFS.unlink(missing_ok=True)
        return {"status": "reset"}
    if args.action == "save":
        data = {k: getattr(args, k) for k in FIELDS + NUMBERS}
        if not valid(data):
            return {"status": "invalid"}
        save(data)
        return {"status": "saved"}
    if args.action in ("read", "choose"):
        saved = read_saved()
        if saved:
            return selected(saved, "saved")
        if args.action == "read":
            return {"status": "unset"}
    dialog = mac_dialog if sys.platform == "darwin" else tk_dialog
    saved = read_saved() if args.action == "edit" else None
    text = panel_text(args.lang, args.handoff, saved)
    return consume(dialog(text), args.action == "preview", args.handoff)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("zh", "en"), default="zh")
    parser.add_argument("--handoff", choices=("available", "unavailable", "unknown"), default="unknown")
    parser.add_argument("--action", choices=("choose", "read", "edit", "preview", "save", "reset"),
                        default="choose")
    for key in FIELDS + NUMBERS:
        parser.add_argument("--" + key.replace("_", "-"), type=int if key in NUMBERS else str)
    args = parser.parse_args()
    try:
        response = handle(args)
    except KeyboardInterrupt:
        response = {"status": "cancelled"}
    except (ImportError, OSError, RuntimeError, ValueError, TypeError, KeyError, subprocess.SubprocessError):
        response = {"status": "unavailable"}
    print(json.dumps(response))


if __name__ == "__main__":
    main()
