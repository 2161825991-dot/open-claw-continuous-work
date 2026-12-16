// Run through osascript. All task and preference handling stays in the caller.
ObjC.import("AppKit");

function buildPanel(t) {
    const app = $.NSApplication.sharedApplication;
    const alert = $.NSAlert.alloc.init;
    if (Number($.NSProcessInfo.processInfo.operatingSystemVersion.majorVersion) >= 11) {
        alert.icon = $.NSImage.imageWithSystemSymbolNameAccessibilityDescription("checklist", t.title);
    }
    alert.messageText = t.title;
    alert.informativeText = t.hint;
    const view = $.NSView.alloc.initWithFrame($.NSMakeRect(0, 0, 392, 308));
    const fields = ["work", "mode", "report", "time"];
    const controls = fields.map((key, i) => {
        const y = 278 - i * 67;
        const label = $.NSTextField.labelWithString(t.questions[i]);
        label.frame = $.NSMakeRect(2, y, 385, 22);
        view.addSubview(label);
        const field = $.NSPopUpButton.alloc.initWithFramePullsDown(
            $.NSMakeRect(0, y - 30, 392, 28), false);
        t[key].forEach(title => { field.addItemWithTitle(title); });
        field.selectItemAtIndex(t.initial[i]);
        view.addSubview(field);
        return field;
    });
    const remember = $.NSButton.alloc.initWithFrame($.NSMakeRect(1, 6, 385, 26));
    remember.setButtonType($.NSSwitchButton);
    remember.title = t.remember;
    remember.state = 0;
    view.addSubview(remember);
    alert.accessoryView = view;
    alert.addButtonWithTitle(t.start);
    const cancel = alert.addButtonWithTitle(t.cancel);
    cancel.keyEquivalent = "\x1b";
    return {app, alert, controls, remember};
}

function readPanel(panel, confirmed) {
    if (!confirmed) return "null";
    return JSON.stringify({
        indices: panel.controls.map(field => Number(field.indexOfSelectedItem)),
        remember: Number(panel.remember.state) === 1
    });
}

function run(argv) {
    const panel = buildPanel(JSON.parse(argv[0]));
    panel.app.activateIgnoringOtherApps(true);
    return readPanel(panel, Number(panel.alert.runModal) === 1000);
}
