# Motor DC UI - Quick Reference Card

## macOS Users

### Run the App (Right Now!)
```bash
./dist/MotorDC_UI/MotorDC_UI
```

### Create a Launcher Script
Save as `Run Motor DC.command`:
```bash
#!/bin/bash
cd "$(dirname "$0")"
./dist/MotorDC_UI/MotorDC_UI
```
Then: `chmod +x "Run Motor DC.command"` and double-click

### Troubleshoot
- Permission error: `chmod +x ./dist/MotorDC_UI/MotorDC_UI`
- Can't open: Right-click → Open (ignore security warning)
- What to share: Entire `dist/MotorDC_UI` folder

---

## Windows Users

### Step 1: Copy to Windows
Copy the entire project folder to Windows machine

### Step 2: Build the Executable
Double-click: `build_windows.bat`

### Step 3: Run the App
1. Navigate to: `dist\MotorDC_UI\`
2. Double-click: `MotorDC_UI.exe`

### Create a Shortcut
1. Right-click `MotorDC_UI.exe`
2. Select: "Send to" → "Desktop (create shortcut)"
3. Done! Double-click shortcut anytime

### What to Share
Entire `dist\MotorDC_UI` folder (or just the `.exe` + `_internal` folder)

---

## Both Platforms

### Basic Usage
1. Run executable
2. Adjust parameters with left controls
3. Watch graphs update in real-time
4. Check test indicators (OK/FAIL)

### View Different Graphs
Click tabs at top:
- **Raspunsuri OL** - Step responses
- **Evolutia starilor** - State evolution
- **Loc radacini** - Root locus
- **Bode** - Frequency response

### Key Indicators
- **tr < 0.04s** ✓/✗ Rise time
- **OS < 16%** ✓/✗ Overshoot
- **Ess = 0** ✓/✗ Steady-state error

---

## Files Overview

| File | Use |
|------|-----|
| `START_HERE.md` | Overview (this reference) |
| `RUNNING_THE_APP.md` | Detailed run instructions |
| `BUILD_GUIDE.md` | Advanced build options |
| `WINDOWS_BUILD_GUIDE.md` | Windows step-by-step |
| `build_mac.sh` | MAC build script |
| `build_windows.bat` | Windows build script |
| `dist/MotorDC_UI/` | The executable folder |

---

## Executable Locations

### After Building

**macOS:**
```
dist/MotorDC_UI/MotorDC_UI
```

**Windows (after build_windows.bat):**
```
dist\MotorDC_UI\MotorDC_UI.exe
```

---

## Support

- **Not running?** → See RUNNING_THE_APP.md
- **Building issues?** → See BUILD_GUIDE.md or WINDOWS_BUILD_GUIDE.md
- **Want to customize?** → See BUILD_GUIDE.md

---

## Quick Facts

✓ **Standalone** - No Python needed to run
✓ **Cross-platform** - Windows & macOS
✓ **Bundled** - All libraries included
✓ **Size** - ~146 MB total
✓ **Ready** - macOS executable ready now, Windows build script included

---

## Checklist

### macOS
- [x] Executable created
- [x] Ready to run now
- [ ] User ran: `./dist/MotorDC_UI/MotorDC_UI`

### Windows
- [x] Build script created
- [ ] User copied to Windows
- [ ] User ran `build_windows.bat`
- [ ] User ran `dist\MotorDC_UI\MotorDC_UI.exe`

---

**Version**: 1.0 (April 2026)
**Status**: ✓ Ready for distribution
