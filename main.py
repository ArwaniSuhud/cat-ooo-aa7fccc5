import os

os.umask(0o022)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, mode=0o755, exist_ok=True)
line = (
    "Thank you for your email. My human is on vacation, so I have reviewed "
    "your message, knocked it off the desk, and per policy will reply at "
    "3 a.m. by screaming outside your bedroom door."
)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod(path, 0o644)
