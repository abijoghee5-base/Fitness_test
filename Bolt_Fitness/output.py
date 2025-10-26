import subprocess
import sys
from pathlib import Path
import html
import webbrowser
from datetime import datetime

# Configure
PROJECT_DIR = Path(__file__).parent
TEST_SCRIPT = PROJECT_DIR / "test_fitness_app.py"
OUT_DIR = PROJECT_DIR / "test_reports"
OUT_DIR.mkdir(exist_ok=True)

if not TEST_SCRIPT.exists():
    print(f"Test script not found: {TEST_SCRIPT}")
    sys.exit(1)

# Run tests using the same Python interpreter
proc = subprocess.run([sys.executable, str(TEST_SCRIPT)], capture_output=True, text=True)
raw_out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")

# Simple HTML escaping and coloring for PASS/FAIL lines
escaped = html.escape(raw_out)
lines = escaped.splitlines()
html_lines = []
for ln in lines:
    if "✓ PASS" in ln or ("PASS:" in ln and "FAIL" not in ln):
        html_lines.append(f'<div style="color:green;font-family:monospace;">{ln}</div>')
    elif "✗ FAIL" in ln or "FAIL:" in ln or "FAILED" in ln:
        html_lines.append(f'<div style="color:red;font-family:monospace;">{ln}</div>')
    elif "TEST SUMMARY" in ln or "TESTS" in ln and ("Total" in ln or "Passed" in ln or "Failed" in ln):
        html_lines.append(f'<div style="font-weight:bold;font-family:monospace;">{ln}</div>')
    else:
        html_lines.append(f'<div style="font-family:monospace;">{ln}</div>')

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
out_file = OUT_DIR / f"test_results_{timestamp}.html"
html_content = f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Test Results - {timestamp}</title>
</head>
<body>
  <h2>Test Results - {timestamp}</h2>
  <div style="white-space:pre-wrap;">{"".join(html_lines)}</div>
</body>
</html>
"""
out_file.write_text(html_content, encoding="utf-8")
print(f"Wrote HTML report: {out_file}")

# Open in default browser (Windows friendly)
webbrowser.open(out_file.as_uri())