"""Optional local chooser. Print one JSON result. Never run the task or persist a choice."""
import argparse
import json
import subprocess
import sys

MODES = ("manual", "auto", "current", "custom")
TEXT = {
    "zh": (
        "本次任务如何管理上下文？",
        "前两项在 60% 时保存，75% 时尝试压缩。压缩 3 次或空间不足时交接。",
        (
            "手动接力 · 生成摘要后暂停，由我开新对话",
            "自动接力 · 允许在同一工作区开新对话并发送摘要继续",
            "仅当前对话 · 不主动压缩或开新对话",
            "自定义 · 返回聊天设置阈值和接力方式",
        ),
        "确认选择", "取消",
    ),
    "en": (
        "How should this task manage context?",
        "First two modes save at 60%, try compaction at 75% and hand off after 3 compactions or low space.",
        (
            "Manual · Pause with a summary for me to transfer",
            "Automatic · Allow a fresh chat in this workspace with the summary to continue",
            "Current chat · No requested compaction or new chat",
            "Custom · Set thresholds and handoff mode in chat",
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
