"""Optional local chooser. Print one JSON result. Never run the task or persist a choice."""
import argparse
import json
import subprocess
import sys

MODES = ("manual", "auto", "current", "custom")
TEXT = {
    "zh": (
        "对话太长时，怎么办？",
        "选前两项，助手会先记下进度。换对话时只带上继续工作需要的信息。",
        (
            "先给我一份进度说明，我自己开新对话（推荐）",
            "让助手开新对话，带上进度接着做",
            "只在这里做，不换对话",
            "我自己设置，回到聊天里填",
        ),
        "确认选择", "取消",
    ),
    "en": (
        "What if this chat gets too long?",
        "The first two options save your progress. Only the details needed to continue go into the next chat.",
        (
            "Give me a summary. I will start a new chat.",
            "Start a new chat with the summary and keep going.",
            "Stay in this chat.",
            "Let me choose the details in chat.",
        ),
        "Confirm", "Cancel",
    ),
}

MAC_DIALOG = """
on run argv
    set choices to items 5 thru 8 of argv
    set answer to choose from list choices with title (item 1 of argv) with prompt (item 2 of argv) OK button name (item 3 of argv) cancel button name (item 4 of argv) without multiple selections allowed and empty selection allowed
    if answer is false then return "cancel"
    repeat with i from 1 to 4
        if (item 1 of answer) is (item i of choices) then return i as text
    end repeat
    return "cancel"
end run
"""


def mac_dialog(text):
    title, help_text, labels, ok, cancel = text
    args = ["/usr/bin/osascript", "-e", MAC_DIALOG, title, help_text, ok, cancel, *labels]
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    code = result.stdout.strip()
    return MODES[int(code) - 1] if code in ("1", "2", "3", "4") else None


def tk_dialog(text):
    import tkinter as tk
    from tkinter import ttk

    title, help_text, labels, ok, cancel = text
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        raise RuntimeError("Desktop unavailable") from exc
    root.title(title)
    box = ttk.Frame(root, padding=20)
    box.pack(fill="both", expand=True)
    ttk.Label(box, text=help_text, wraplength=460).pack(anchor="w", pady=(0, 12))
    selected = tk.StringVar(root, value="")
    result = None

    def confirm():
        nonlocal result
        if selected.get() in MODES:
            result = selected.get()
            root.destroy()

    footer = ttk.Frame(box)
    button = ttk.Button(footer, text=ok, command=confirm, state="disabled")
    for mode, label in zip(MODES, labels):
        ttk.Radiobutton(box, text=label, variable=selected, value=mode,
                        command=lambda: button.configure(state="normal")).pack(anchor="w", pady=5)
    footer.pack(fill="x", pady=(14, 0))
    button.pack(side="right")
    ttk.Button(footer, text=cancel, command=root.destroy).pack(side="right", padx=8)
    root.bind("<Escape>", lambda event: root.destroy())
    root.mainloop()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=TEXT, default="zh")
    args = parser.parse_args()
    try:
        dialog = mac_dialog if sys.platform == "darwin" else tk_dialog
        mode = dialog(TEXT[args.lang])
    except KeyboardInterrupt:
        mode = None
    except (ImportError, OSError, RuntimeError, subprocess.SubprocessError):
        print(json.dumps({"status": "unavailable"}))
        return
    if mode == "custom":
        response = {"status": "needs_input"}
    elif mode in MODES:
        response = {"status": "selected", "mode": mode}
    else:
        response = {"status": "cancelled"}
    print(json.dumps(response))


if __name__ == "__main__":
    main()
