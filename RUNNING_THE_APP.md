# Motor DC UI - Running the Application

## For macOS Users

### Option 1: Run from Terminal (Recommended)
```bash
cd <path-to-dist-folder>
./MotorDC_UI/MotorDC_UI
```

### Option 2: Create a Double-Click Launcher
1. Create a file named `Run Motor DC.command` with this content:
```bash
#!/bin/bash
cd "$(dirname "$0")"
./MotorDC_UI/MotorDC_UI
```

2. Make it executable:
```bash
chmod +x "Run Motor DC.command"
```

3. Double-click to run

---

## For Windows Users

### Option 1: Double-Click (Easiest)
Simply double-click: `MotorDC_UI\MotorDC_UI.exe`

### Option 2: Run from Command Prompt/PowerShell
```cmd
MotorDC_UI\MotorDC_UI.exe
```

### Option 3: Create a Shortcut
1. Right-click `MotorDC_UI\MotorDC_UI.exe`
2. Select "Send to" → "Desktop (create shortcut)"
3. Double-click the shortcut on your desktop

---

## First Run

When you run the app for the first time:
- It may take a few seconds to start (loading dependencies)
- You should see the Motor DC control application window
- The interface shows:
  - **Left panel**: Motor parameters & controller settings
  - **Right panel**: Interactive graphs (response, states, root locus, Bode)

---

## Using the Application

### Parameter Adjustment
1. Use the sliders and spinboxes on the left panel
2. The graphs update in real-time
3. Performance metrics show on the left (tr, Os, ts, Ess)

### View Different Plots
Click the tabs at the top right to switch between:
- **Raspunsuri OL / BCI** - Open loop and closed loop step responses
- **Evolutia starilor** - Evolution of system states
- **Loc de radacini** - Root locus diagram
- **Diagrama Bode OL** - Bode diagram

### Test Indicators
Check the "OK/FAIL" indicators on the left panel:
- **tr < 0.04s** - Rise time requirement
- **OS < 16%** - Overshoot requirement
- **Ess = 0** - Steady-state error requirement

---

## Troubleshooting

### macOS: "Permission denied" error
```bash
chmod +x ./MotorDC_UI/MotorDC_UI
```

### macOS: "Cannot open" security warning
1. Open Finder
2. Right-click the executable
3. Select "Open"
4. Click "Open" in the security dialog

### Windows: Antivirus Warning
- Windows Defender may flag the executable (false positive)
- Click "More info" → "Run anyway"
- Or temporarily disable antivirus during execution

### App Won't Start
1. Make sure you have the entire `MotorDC_UI` folder (with `_internal` subfolder)
2. Don't move just the executable - move the whole folder
3. Check that you have ~500 MB free disk space

---

## Getting Help

If the app doesn't work:
1. Try running from the command line to see error messages
2. Check that all files in the `MotorDC_UI` folder are intact
3. Ensure you have compatible OS version:
   - macOS 10.13+
   - Windows 7+ (Windows 10/11 recommended)

---

## Building a New Executable

See `BUILD_GUIDE.md` for instructions on creating executables from source code.
