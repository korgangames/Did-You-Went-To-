"""
Build standalone, signed Android APK (TurkeyTravelMap.apk) for Turkey Travel Map.
Uses the Android SDK build-tools (aapt2, d8, zipalign, apksigner) and OpenJDK 21.
"""

import os
import sys
import shutil
import zipfile
import subprocess
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

# Locate tools
JDK_DIR = Path(r"C:\Program Files\Microsoft\jdk-21.0.13.103-hotspot")
if not JDK_DIR.exists():
    # Check JAVA_HOME
    java_home = os.environ.get("JAVA_HOME")
    if java_home and Path(java_home).exists():
        JDK_DIR = Path(java_home)
    else:
        raise RuntimeError(f"JDK not found at {JDK_DIR}")

JAVAC = JDK_DIR / "bin" / "javac.exe"
KEYTOOL = JDK_DIR / "bin" / "keytool.exe"

SDK_DIR = Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk"
if not SDK_DIR.exists():
    raise RuntimeError(f"Android SDK not found at {SDK_DIR}")

ANDROID_JAR = SDK_DIR / "platforms" / "android-34" / "android.jar"
if not ANDROID_JAR.exists():
    raise RuntimeError(f"android.jar not found at {ANDROID_JAR}")

BUILD_TOOLS_DIR = SDK_DIR / "build-tools" / "34.0.0"
if not BUILD_TOOLS_DIR.exists():
    raise RuntimeError(f"build-tools 34.0.0 not found at {BUILD_TOOLS_DIR}")

AAPT2 = BUILD_TOOLS_DIR / "aapt2.exe"
D8 = BUILD_TOOLS_DIR / "d8.bat"
ZIPALIGN = BUILD_TOOLS_DIR / "zipalign.exe"
APKSIGNER = BUILD_TOOLS_DIR / "apksigner.bat"

BUILD_DIR = ROOT_DIR / ".build_apk"
OUTPUT_APK = ROOT_DIR / "TurkeyTravelMap.apk"

def run_cmd(cmd, desc=""):
    print(f"--> {desc}...")
    env = os.environ.copy()
    env["JAVA_HOME"] = str(JDK_DIR)
    env["PATH"] = f"{JDK_DIR / 'bin'};{BUILD_TOOLS_DIR};{env.get('PATH', '')}"
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, env=env)
    if res.returncode != 0:
        print(f"FAILED: {desc}")
        print("STDOUT:", res.stdout)
        print("STDERR:", res.stderr)
        sys.exit(res.returncode)
    return res.stdout

def main():
    print("=" * 60)
    print("Building Turkey Travel Map Android APK (TurkeyTravelMap.apk)")
    print("=" * 60)

    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    BUILD_DIR.mkdir(parents=True)

    # 1. Prepare directory structure
    src_dir = BUILD_DIR / "src" / "com" / "korgangames" / "turkeytravelmap"
    src_dir.mkdir(parents=True)
    res_dir = BUILD_DIR / "res"
    values_dir = res_dir / "values"
    values_dir.mkdir(parents=True)
    mipmap_dir = res_dir / "mipmap-xxhdpi"
    mipmap_dir.mkdir(parents=True)
    assets_dir = BUILD_DIR / "assets"
    assets_dir.mkdir(parents=True)
    bin_dir = BUILD_DIR / "bin"
    bin_dir.mkdir(parents=True)

    # 2. Copy launcher icon
    icon_src = ROOT_DIR / "icon-192.png"
    if icon_src.exists():
        shutil.copy2(icon_src, mipmap_dir / "ic_launcher.png")

    # 3. Create strings.xml and styles.xml
    (values_dir / "strings.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Turkey Travel Map</string>
</resources>
""", encoding="utf-8")

    (values_dir / "styles.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="@android:style/Theme.NoTitleBar.Fullscreen">
        <item name="android:windowBackground">@android:color/black</item>
    </style>
</resources>
""", encoding="utf-8")

    # 4. Create AndroidManifest.xml
    manifest_path = BUILD_DIR / "AndroidManifest.xml"
    manifest_path.write_text("""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.korgangames.turkeytravelmap"
    android:versionCode="192"
    android:versionName="1.9.2">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher"
        android:supportsRtl="true"
        android:theme="@style/AppTheme"
        android:hardwareAccelerated="true">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden|smallestScreenSize|screenLayout"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""", encoding="utf-8")

    # 5. Create MainActivity.java
    main_activity_path = src_dir / "MainActivity.java"
    main_activity_path.write_text("""package com.korgangames.turkeytravelmap;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.GeolocationPermissions;
import android.view.KeyEvent;
import android.view.Window;
import android.Manifest;
import android.content.pm.PackageManager;
import android.os.Build;

public class MainActivity extends Activity {
    private WebView webView;

    static class GeoWebChromeClient extends WebChromeClient {
        @Override
        public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback callback) {
            callback.invoke(origin, true, false);
        }
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        requestWindowFeature(Window.FEATURE_NO_TITLE);

        webView = new WebView(this);
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        settings.setAllowFileAccessFromFileURLs(true);
        settings.setAllowUniversalAccessFromFileURLs(true);
        settings.setGeolocationEnabled(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setUseWideViewPort(true);
        settings.setLoadWithOverviewMode(true);

        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new GeoWebChromeClient());

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
                requestPermissions(new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION}, 100);
            }
        }

        setContentView(webView);
        webView.loadUrl("file:///android_asset/index.html");
    }

    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
""", encoding="utf-8")

    # 6. Copy web application assets into assets/
    asset_files = [
        "index.html",
        "style.css",
        "app.js",
        "turkey-data.js",
        "manifest.json",
        "icon.svg",
        "favicon.svg",
        "favicon.ico",
        "favicon-16x16.png",
        "favicon-32x32.png",
        "apple-touch-icon.png",
        "icon-192.png",
        "icon-512.png"
    ]
    for fname in asset_files:
        src_f = ROOT_DIR / fname
        if src_f.exists():
            shutil.copy2(src_f, assets_dir / fname)
            print(f"  + Added asset: {fname} ({src_f.stat().st_size:,} bytes)")

    # 7. Compile resources with aapt2
    compiled_res = BUILD_DIR / "compiled_res.zip"
    run_cmd(f'"{AAPT2}" compile --dir "{res_dir}" -o "{compiled_res}"', "Compiling Android resources (aapt2)")

    # 8. Link resources and assets with aapt2
    unaligned_apk = BUILD_DIR / "unaligned.apk"
    run_cmd(
        f'"{AAPT2}" link --manifest "{manifest_path}" -I "{ANDROID_JAR}" '
        f'-A "{assets_dir}" -o "{unaligned_apk}" "{compiled_res}" '
        f'--java "{BUILD_DIR / "src"}" --auto-add-overlay',
        "Linking APK resources, manifest, and assets (aapt2)"
    )

    # 9. Compile Java sources
    java_files = list((BUILD_DIR / "src").rglob("*.java"))
    java_files_str = " ".join(f'"{f}"' for f in java_files)
    run_cmd(
        f'"{JAVAC}" --release 8 -g:none -encoding UTF-8 -cp "{ANDROID_JAR}" {java_files_str} -d "{bin_dir}"',
        "Compiling Java sources (javac)"
    )

    # 10. Convert .class to classes.dex using d8
    class_files = list(bin_dir.rglob("*.class"))
    class_files_str = " ".join(f'"{f}"' for f in class_files)
    dex_dir = BUILD_DIR / "dex"
    dex_dir.mkdir(parents=True)
    run_cmd(
        f'"{D8}" --min-api 24 --lib "{ANDROID_JAR}" --output "{dex_dir}" {class_files_str}',
        "Converting bytecode to Dalvik executable (d8)"
    )

    # 11. Add classes.dex into unaligned.apk
    classes_dex = dex_dir / "classes.dex"
    print("--> Adding classes.dex to APK...")
    with zipfile.ZipFile(unaligned_apk, "a") as apk_zip:
        apk_zip.write(classes_dex, "classes.dex")

    # 12. Zipalign APK
    aligned_apk = BUILD_DIR / "aligned.apk"
    run_cmd(f'"{ZIPALIGN}" -p -f 4 "{unaligned_apk}" "{aligned_apk}"', "Aligning APK (zipalign)")

    # 13. Create keystore if needed
    keystore = BUILD_DIR / "release.keystore"
    if not keystore.exists():
        run_cmd(
            f'"{KEYTOOL}" -genkeypair -v -keystore "{keystore}" -alias turkeymap '
            f'-keyalg RSA -keysize 2048 -validity 10000 -storepass turkeymap2026 -keypass turkeymap2026 '
            f'-dname "CN=TurkeyTravelMap, OU=KorganGames, O=KorganGames, L=Istanbul, ST=Istanbul, C=TR"',
            "Generating release signing key"
        )

    # 14. Sign APK with apksigner
    run_cmd(
        f'"{APKSIGNER}" sign --ks "{keystore}" --ks-pass pass:turkeymap2026 '
        f'--key-pass pass:turkeymap2026 --out "{OUTPUT_APK}" "{aligned_apk}"',
        "Signing APK with v2/v3 signatures (apksigner)"
    )

    # 15. Verify signed APK
    verify_out = run_cmd(f'"{APKSIGNER}" verify --verbose "{OUTPUT_APK}"', "Verifying signed APK")
    print(verify_out.strip())

    print("\n" + "=" * 60)
    print(f"SUCCESS! Standalone Android APK created:")
    print(f"  Path: {OUTPUT_APK}")
    print(f"  Size: {OUTPUT_APK.stat().st_size / (1024*1024):.2f} MB ({OUTPUT_APK.stat().st_size:,} bytes)")
    print("=" * 60)

    # Cleanup temp build directory
    shutil.rmtree(BUILD_DIR, ignore_errors=True)

if __name__ == "__main__":
    main()
