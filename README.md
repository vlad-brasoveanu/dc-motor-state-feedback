# Motor DC UI

Interactive Python application for DC motor control design and analysis using state feedback control.

## Overview

This is a PyQt5-based GUI application that allows real-time simulation and visualization of a DC motor system with:
- Live parameter adjustment
- Interactive step response visualization
- State evolution tracking
- Root locus diagram
- Bode magnitude and phase plots
- Performance metrics (rise time, overshoot, settling time)

## Features

- **Real-time Parameter Control**: Adjust motor parameters (J, b, K, R, L) instantly
- **Controller Design**: Configure state feedback gains with automatic pole placement
- **Performance Monitoring**: Watch rise time, overshoot, and steady-state error in real-time
- **Multiple Plot Views**: 
  - Open-loop vs Closed-loop step responses
  - State evolution over time
  - Root locus with pole placement
  - Frequency response (Bode diagram)
- **White Mode UI**: Clean, professional interface with visible text

## Quick Start

### Option 1: Run from Source (Recommended for Development)

**Prerequisites:**
- Python 3.10+
- ~500 MB disk space

**Steps:**
```bash
# Clone the repository
git clone https://github.com/yourusername/motor-dc-ui.git
cd motor-dc-ui

# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate      # macOS/Linux
# or
.venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python motor_dc_ui.py
```

### Option 2: Download Pre-Built Executable (Easiest)

**For macOS:**
1. Download the latest release from [Releases](https://github.com/yourusername/motor-dc-ui/releases)
2. Extract the folder
3. Run: `./dist/MotorDC_UI/MotorDC_UI`

**For Windows:**
1. Download the latest release
2. Extract the folder
3. Double-click: `dist\MotorDC_UI\MotorDC_UI.exe`

No Python installation needed!

---

## Building Standalone Executables

### For macOS
```bash
./build_mac.sh
```
Output: `dist/MotorDC_UI/MotorDC_UI` (~146 MB)

### For Windows
```batch
build_windows.bat
```
Output: `dist\MotorDC_UI\MotorDC_UI.exe` (~146 MB)

**See [BUILD_GUIDE.md](BUILD_GUIDE.md) for detailed instructions.**

---

## Running Without Terminal

### macOS
```bash
./launch_mac.command
```

### Windows
Double-click one of:
- `launch_windows.vbs` (Best - completely hidden)
- `launch_windows.bat`
- `dist\MotorDC_UI\MotorDC_UI.exe` (Direct executable)

**See [HIDDEN_LAUNCH_GUIDE.md](HIDDEN_LAUNCH_GUIDE.md) for more options.**

---

## System Requirements

### For Running from Source
- **Python**: 3.10+
- **OS**: Windows 7+, macOS 10.13+, Linux
- **RAM**: 2 GB
- **Disk**: 500 MB

### For Running Pre-Built Executable
- **OS**: Windows 7+, macOS 10.13+
- **RAM**: 400 MB
- **Disk**: 500 MB
- **Python**: Not required!

---

## Project Structure

```
motor-dc-ui/
├── motor_dc_ui.py              (Main application - 627 lines)
├── build_mac.sh                (macOS build script)
├── build_windows.bat           (Windows build script)
├── launch_mac.command          (macOS launcher)
├── launch_windows.bat          (Windows launcher)
├── launch_windows.vbs          (Windows VBScript launcher)
├── launch_hidden.py            (Python launcher)
│
├── requirements.txt            (Python dependencies)
├── motor_dc_ui.spec            (PyInstaller configuration)
│
├── README.md                   (This file)
├── .gitignore                  (Git ignore rules)
├── START_HERE.md               (Getting started guide)
├── QUICK_REFERENCE.md          (Quick reference card)
├── RUNNING_THE_APP.md          (How to run)
├── BUILD_GUIDE.md              (Complete build guide)
├── WINDOWS_BUILD_GUIDE.md      (Windows-specific guide)
├── HIDDEN_LAUNCH_GUIDE.md      (Running without terminal)
├── HIDDEN_TERMINAL_SUMMARY.md  (Technical details)
├── EXECUTABLES_README.md       (Executive summary)
├── COMPLETION_SUMMARY.md       (Project summary)
├── DOCUMENTATION_INDEX.md      (Documentation map)
│
└── dist/                       (Executables - built via scripts)
    └── MotorDC_UI/
        ├── MotorDC_UI          (macOS executable)
        └── _internal/          (Bundled dependencies)
```

---

## Usage Guide

### Adjusting Parameters

1. **Motor Physical Parameters** (Left panel)
   - Inertia (J), friction (b), motor constant (K), resistance (R), inductance (L)
   - Change values with spinboxes - graphs update in real-time

2. **Controller Parameters**
   - Damping ratio (ζ): Use slider 0.1 - 0.99
   - Natural frequency (ωn): Use slider 50 - 1500 rad/s
   - Or directly edit K₁, K₂, K₃ gains

3. **View Performance**
   - Rise time (tr) - Green ✓ if < 0.04s
   - Overshoot (OS) - Green ✓ if < 16%
   - Steady-state error (Ess) - Green ✓ if ≈ 0
   - Precompensator gain (Nr)

### Viewing Different Plots

Click tabs to switch between:
- **Raspunsuri OL / BCI** - Step responses (open-loop vs closed-loop)
- **Evolutia starilor** - Evolution of position, velocity, and current
- **Loc de radacini** - Root locus with pole placement visualization
- **Diagrama Bode OL** - Magnitude and phase frequency response

### Test Indicators

The three semaphores show:
- **tr < 0.04s**: Rise time requirement
- **OS < 16%**: Overshoot requirement
- **Ess = 0**: Steady-state error requirement

All should be **OK** (green) for optimal control design.

---

## Technical Details

### Control System
- **State-space representation** of DC motor dynamics
- **Pole placement** via Ackermann formula
- **State feedback** controller design
- **Precompensator** for unit step tracking

### Libraries Used
- **NumPy**: Numerical computations
- **SciPy**: Signal processing and linear algebra
- **Matplotlib**: Real-time graph plotting
- **PyQt5**: GUI framework

### Default Parameters
- Motor inertia (J): 3.2284e-6 kg·m²
- Friction coefficient (b): 3.5077e-6 N·m·s
- Motor constant (K): 0.0274 Nm/A
- Resistance (R): 4.0 Ω
- Inductance (L): 2.75e-6 H

---

## Building and Distribution

### Create Standalone Executable

**macOS:**
```bash
./build_mac.sh
```

**Windows:**
```batch
build_windows.bat
```

### Release on GitHub

After building:
1. Create a GitHub release
2. Upload `dist/MotorDC_UI/` as a zip file
3. Tag as `v1.0`, `v1.1`, etc.
4. Users can download pre-built executables

**See [BUILD_GUIDE.md](BUILD_GUIDE.md) for advanced options.**

---

## Troubleshooting

### App Won't Start
- **macOS**: Try `chmod +x ./dist/MotorDC_UI/MotorDC_UI`
- **Windows**: Run as Administrator or disable antivirus
- Ensure entire `dist/MotorDC_UI/` folder is copied (with `_internal/` subfolder)

### "Permission Denied" on macOS
```bash
chmod +x ./dist/MotorDC_UI/MotorDC_UI
chmod +x ./launch_mac.command
chmod +x ./build_mac.sh
```

### Build Fails
1. Ensure Python 3.10+ is installed
2. Activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Run appropriate build script (macOS: `./build_mac.sh`, Windows: `build_windows.bat`)

### Graphs Not Updating
- Check that all spinbox values are within valid ranges
- Try clicking "Reset implicit" button
- Restart the application

---

## Development

### Setting Up Dev Environment
```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
pip install -r requirements.txt
```

### Running in Development Mode
```bash
python motor_dc_ui.py
```

### Building for Release
See [BUILD_GUIDE.md](BUILD_GUIDE.md) for complete instructions.

---

## License

[Specify your license here - MIT, GPL, etc.]

---

## Author

Created for PASC (Process and Analysis of Control Systems) course
- Author: [Your Name]
- Date: April 2026
- Course: Power Electronics, AC, Safety (PASC)

---

## Documentation

- **START_HERE.md** - Project overview and getting started
- **QUICK_REFERENCE.md** - Quick reference card
- **RUNNING_THE_APP.md** - How to run the application
- **BUILD_GUIDE.md** - Complete build instructions
- **WINDOWS_BUILD_GUIDE.md** - Windows-specific build guide
- **HIDDEN_LAUNCH_GUIDE.md** - Running without terminal
- **DOCUMENTATION_INDEX.md** - Complete documentation index

---

## Support

For issues or questions:
1. Check the documentation files above
2. Review [TROUBLESHOOTING section](#troubleshooting)
3. Check [GitHub Issues](https://github.com/yourusername/motor-dc-ui/issues)

---

## Version History

### v1.0 (April 3, 2026)
- Initial release
- Complete DC motor control application
- Both macOS and Windows executables
- Comprehensive documentation
- All performance requirements met (tr < 0.04s, OS < 16%, Ess ≈ 0)

---

**Status**: ✓ Production Ready

Standalone executables for Windows and macOS. No Python installation required for end users.
