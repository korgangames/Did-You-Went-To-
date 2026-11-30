"""
Generate iOS Apple Configuration Profile (TurkeyTravelMap.mobileconfig)
for one-click home screen Web Clip installation on iPhone and iPad.
"""

import base64
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

def main():
    icon_path = ROOT_DIR / "apple-touch-icon.png"
    icon_b64 = ""
    if icon_path.exists():
        icon_b64 = base64.b64encode(icon_path.read_bytes()).decode("ascii")

    profile_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>FullScreen</key>
            <true/>
            <key>Icon</key>
            <data>
{icon_b64}
            </data>
            <key>IsRemovable</key>
            <true/>
            <key>Label</key>
            <string>Turkey Map</string>
            <key>PayloadDescription</key>
            <string>Adds Turkey Travel Map to iPhone &amp; iPad Home Screen as a standalone full-screen web app.</string>
            <key>PayloadDisplayName</key>
            <string>Turkey Travel Map</string>
            <key>PayloadIdentifier</key>
            <string>com.korgangames.turkeytravelmap.webclip</string>
            <key>PayloadType</key>
            <string>com.apple.webClip.managed</string>
            <key>PayloadUUID</key>
            <string>3B7A843C-650D-47C2-9BF1-92D14BC78B5D</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>Precomposed</key>
            <true/>
            <key>URL</key>
            <string>https://korgangames.github.io/Did-You-Went-To-/</string>
        </dict>
    </array>
    <key>PayloadDescription</key>
    <string>Configures Turkey Travel Map Web Clip on iOS.</string>
    <key>PayloadDisplayName</key>
    <string>Turkey Travel Map (iOS Home Screen)</string>
    <key>PayloadIdentifier</key>
    <string>com.korgangames.turkeytravelmap.profile</string>
    <key>PayloadOrganization</key>
    <string>Korgan Games</string>
    <key>PayloadRemovalDisallowed</key>
    <false/>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>A51B057C-3965-4EEB-9E3E-74B611D31968</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
"""
    out_file = ROOT_DIR / "TurkeyTravelMap.mobileconfig"
    out_file.write_text(profile_content, encoding="utf-8")
    print(f"Generated iOS profile: {out_file} ({out_file.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
