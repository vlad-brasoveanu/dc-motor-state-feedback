# Motor DC UI - Windows Build Instructions

## For Windows Users

### One-Time Setup (First time only)

#### Step 1: Install Python
1. Download Python 3.10+ from [python.org](https://www.python.org/downloads/)
2. Run installer
3. ✓ **IMPORTANT**: Check "Add Python to PATH"
4. Choose "Install Now" or customize
5. Verify installation - open Command Prompt and run:
   ```cmd
   python --version
   ```

#### Step 2: Open Command Prompt
1. Press `Windows Key + R`
2. Type: `cmd`
3. Press Enter

#### Step 3: Navigate to Project Folder
```cmd
cd "C:\path\to\Proiect PASC"
```
(Replace with your actual path)

#### Step 4: Create Virtual Environment
```cmd
python -m venv .venv
```

#### Step 5: Create Build Folder Structure
Copy `build_windows.bat` to your project folder if not already there.

---

### Building the Executable

#### Simple Method (Recommended)

1. **Double-click** `build_windows.bat` in the project folder
2. Wait for the build to complete (takes 2-3 minutes)
3. When done, you'll see:
   ```
   ================================
   Build complete!
   ================================
   ```

#### Alternative: Command Prompt Method

1. Open Command Prompt in the project folder
2. Run:
   ```cmd
   build_windows.bat
   ```
3. When done, the executable is ready

---

### Finding Your Executable

After successful build, you'll find:
```
dist\MotorDC_UI\MotorDC_UI.exe
```

---

### Running the Executable

#### Option 1: Double-Click
Navigate to `dist\MotorDC_UI\` and double-click `MotorDC_UI.exe`

#### Option 2: Command Prompt
```cmd
dist\MotorDC_UI\MotorDC_UI.exe
```

#### Option 3: Create Desktop Shortcut
1. Navigate to `dist\MotorDC_UI\`
2. Right-click `MotorDC_UI.exe`
3. Select "Send to" → "Desktop (create shortcut)"
4. A shortcut appears on your desktop - double-click to run

---

### Troubleshooting

#### Issue: "python is not recognized"
**Solution**: Add Python to PATH:
1. Press `Windows Key + R`
2. Type: `sysdm.cpl` (opens System Properties)
3. Go to "Advanced" tab
4. Click "Environment Variables"
5. Edit "PATH" and add: `C:\Users\YourUsername\AppData\Local\Programs\Python\Python313`
6. Restart Command Prompt

#### Issue: "'build_windows.bat' is not recognized"
**Solution**: Make sure you're in the correct folder:
```cmd
cd "C:\path\to\Proiect PASC"
```

#### Issue: Build takes too long
This is normal! The first build can take 3-5 minutes:
- It's downloading and packaging all dependencies
- Subsequent builds are faster

#### Issue: "Permission denied" errors
**Solution**: Run Command Prompt as Administrator:
1. Right-click `cmd.exe`
2. Select "Run as administrator"
3. Then run the build script

#### Issue: "No space left on device"
**Solution**: You need at least 2 GB free space for building:
1. Delete unnecessary files
2. Or use a different drive with more space

---

### After Building

The complete executable is in: `dist\MotorDC_UI\`

#### What's Inside:
- `MotorDC_UI.exe` - The application (11 MB)
- `_internal\` - All dependencies (135 MB)
- Total: ~146 MB

#### To Share:
1. Copy the entire `dist\MotorDC_UI` folder
2. Users can run `MotorDC_UI.exe` directly
3. No installation needed
4. No Python required on their computer

---

### Customizing the Build

#### Change App Name
Edit `build_windows.bat`:
- Find: `--name "MotorDC_UI"`
- Change to: `--name "MyAppName"`

#### Add Custom Icon
1. Get a `.ico` file
2. Edit `build_windows.bat`:
   - Find: `--icon=None`
   - Change to: `--icon=your_icon.ico`

---

### Command Prompt Reference

| Command | Purpose |
|---------|---------|
| `cd path` | Navigate to folder |
| `dir` | List files |
| `cls` | Clear screen |
| `python --version` | Check Python version |
| `build_windows.bat` | Run build script |

---

### Antivirus Warning

Windows Defender might show a warning:
- Click "More info"
- Click "Run anyway"
- Or temporarily disable antivirus

This is a false positive - the executable is safe.

---

### Need More Help?

See:
- **BUILD_GUIDE.md** - Advanced build options
- **RUNNING_THE_APP.md** - How to use the app
- **EXECUTABLES_README.md** - Overview of all executables

---

## Summary

1. ✓ Copy this folder to Windows
2. ✓ Double-click `build_windows.bat`
3. ✓ Wait for build to complete
4. ✓ Run `dist\MotorDC_UI\MotorDC_UI.exe`
5. ✓ Share the `dist\MotorDC_UI` folder with others!

**No Python installation needed on target computers!**
