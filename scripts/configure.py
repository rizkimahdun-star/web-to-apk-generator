import os, sys, base64, re

app_name = os.environ.get("APP_NAME", "WebApp")
package_name = os.environ.get("PACKAGE_NAME", "com.generated.webapp")
target_url = os.environ.get("TARGET_URL", "https://example.com")
icon_b64 = os.environ.get("ICON_BASE64", "")

with open("app/src/main/res/values/strings.xml", "r", encoding="utf-8") as f:
    s = f.read()
s = re.sub(r'<string name="app_name">.*?</string>', f'<string name="app_name">{app_name}</string>', s)
with open("app/src/main/res/values/strings.xml", "w", encoding="utf-8") as f:
    f.write(s)

with open("app/build.gradle.kts", "r", encoding="utf-8") as f:
    g = f.read()
g = re.sub(r'namespace\s*=\s*".*?"', f'namespace = "{package_name}"', g)
g = re.sub(r'applicationId\s*=\s*".*?"', f'applicationId = "{package_name}"', g)
with open("app/build.gradle.kts", "w", encoding="utf-8") as f:
    f.write(g)

old_kt = "app/src/main/java/com/generated/webapp/MainActivity.kt"
new_dir = f"app/src/main/java/{package_name.replace('.', '/')}"
os.makedirs(new_dir, exist_ok=True)
with open(old_kt, "r", encoding="utf-8") as f:
    kt = f.read()
kt = re.sub(r'^package\s+.*', f'package {package_name}', kt, count=1, flags=re.M)
kt = kt.replace("https://TARGET_URL_PLACEHOLDER", target_url)
with open(f"{new_dir}/MainActivity.kt", "w", encoding="utf-8") as f:
    f.write(kt)
if old_kt != f"{new_dir}/MainActivity.kt":
    os.remove(old_kt)

if icon_b64.strip():
    from PIL import Image
    import io
    img = Image.open(io.BytesIO(base64.b64decode(icon_b64))).convert("RGBA")
    sizes = {"mipmap-mdpi": 48, "mipmap-hdpi": 72, "mipmap-xhdpi": 96, "mipmap-xxhdpi": 144, "mipmap-xxxhdpi": 192}
    for folder, sz in sizes.items():
        p = f"app/src/main/res/{folder}"
        os.makedirs(p, exist_ok=True)
        img.resize((sz, sz), Image.LANCZOS).save(f"{p}/ic_launcher.png")
