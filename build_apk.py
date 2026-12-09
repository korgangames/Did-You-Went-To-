"""
Build standalone, signed Android APK (TurkeyTravelMap.apk) for Turkey Travel Map.
Uses the Android SDK build-tools (aapt2, d8, zipalign, apksigner) and OpenJDK 21.

Fixes & Features in v1.9.5+:
- Explicit <uses-sdk minSdkVersion="24" targetSdkVersion="34" /> + anyDensity="true" + all mipmap icon densities
  (eliminates Android 14+ targetSdk block, false READ_PHONE_STATE permission, and blurry scaling)
- Minimal clean permissions only (INTERNET, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION with required=false)
- Virtual HTTPS origin (https://app.turkeymap.local/) via shouldInterceptRequest instead of file:// universal access flags
- Native Android file & gallery picker (onShowFileChooser) for JSON Restore & Photo Uploads
- Native AndroidBridge saving JSON Backups & PNG Map Exports cleanly to Downloads (MediaStore on Android 10+, SAF on Android 7-9)
- Built-in Over-The-Air (OTA) In-App Auto-Updater from GitHub (SHA-256 verified, zero reinstall needed)
- Persistent release signing keystore (~/.korgangames/turkeytravelmap-release.keystore)
"""

import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image

import generate_version

ROOT_DIR = Path(__file__).resolve().parent

# Locate tools
JDK_DIR = Path(r"C:\Program Files\Microsoft\jdk-21.0.13.103-hotspot")
if not JDK_DIR.exists():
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

# Persistent keystore stored OUTSIDE the git repository so in-place Android upgrades always keep localStorage data
KEYSTORE_DIR = Path.home() / ".korgangames"
KEYSTORE_PATH = KEYSTORE_DIR / "turkeytravelmap-release.keystore"

DENSITY_SIZES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}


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
    # Ensure version.json hashes are fresh before embedding
    manifest_meta = generate_version.build_manifest()
    app_version_name = manifest_meta["version"]
    app_version_code = str(manifest_meta["apkVersionCode"])

    print("=" * 60)
    print(f"Building Turkey Travel Map Android APK v{app_version_name} (code {app_version_code})")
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
    assets_dir = BUILD_DIR / "assets"
    assets_dir.mkdir(parents=True)
    bin_dir = BUILD_DIR / "bin"
    bin_dir.mkdir(parents=True)

    # 2. Generate crisp launcher icons across all Android DPI densities
    icon_src = ROOT_DIR / "icon-512.png"
    if not icon_src.exists():
        icon_src = ROOT_DIR / "icon-192.png"
    if icon_src.exists():
        with Image.open(icon_src) as base_img:
            rgba = base_img.convert("RGBA")
            for folder, px in DENSITY_SIZES.items():
                d_dir = res_dir / folder
                d_dir.mkdir(parents=True, exist_ok=True)
                resized = rgba.resize((px, px), Image.Resampling.LANCZOS)
                resized.save(d_dir / "ic_launcher.png", format="PNG")
                resized.save(d_dir / "ic_launcher_round.png", format="PNG")

    # 3. Create strings.xml and styles.xml
    (values_dir / "strings.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Turkey Travel Map</string>
</resources>
""", encoding="utf-8")

    (values_dir / "styles.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="@android:style/Theme.NoTitleBar">
        <item name="android:windowBackground">@android:color/black</item>
    </style>
</resources>
""", encoding="utf-8")

    # 4. Create clean AndroidManifest.xml with explicit minSdkVersion=24 and targetSdkVersion=34
    manifest_path = BUILD_DIR / "AndroidManifest.xml"
    manifest_path.write_text(f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.korgangames.turkeytravelmap"
    android:versionCode="{app_version_code}"
    android:versionName="{app_version_name}">

    <uses-sdk
        android:minSdkVersion="24"
        android:targetSdkVersion="34" />

    <supports-screens
        android:smallScreens="true"
        android:normalScreens="true"
        android:largeScreens="true"
        android:xlargeScreens="true"
        android:anyDensity="true" />

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

    <uses-feature android:name="android.hardware.location" android:required="false" />
    <uses-feature android:name="android.hardware.location.gps" android:required="false" />
    <uses-feature android:name="android.hardware.location.network" android:required="false" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="@string/app_name"
        android:supportsRtl="true"
        android:theme="@style/AppTheme"
        android:usesCleartextTraffic="false"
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

    # 5. Create MainActivity.java (named static classes only for clean D8 Java 8 dexing)
    main_activity_path = src_dir / "MainActivity.java"
    java_src = """package com.korgangames.turkeytravelmap;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.Window;
import android.webkit.GeolocationPermissions;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;

public class MainActivity extends Activity {
    private static final int FILE_CHOOSER_REQUEST_CODE = 101;
    private static final int SAVE_DOCUMENT_REQUEST_CODE = 102;
    private static final int LOCATION_PERMISSION_REQUEST_CODE = 100;

    private static final String APP_HOST = "app.turkeymap.local";
    private static final String APP_ORIGIN_URL = "https://app.turkeymap.local/index.html";
    private static final String UPDATE_MANIFEST_URL = "https://raw.githubusercontent.com/korgangames/Did-You-Went-To-/main/version.json";
    private static final String BUNDLED_VERSION = "__BUNDLED_VERSION__";
    private static final int BUNDLED_VERSION_CODE = __BUNDLED_VERSION_CODE__;

    private WebView webView;
    private ValueCallback<Uri[]> filePathCallback;
    private byte[] pendingSaveBytes;
    private String pendingSaveFilename;
    private volatile boolean updateRunning = false;

    static class ToastRunnable implements Runnable {
        private final Activity activity;
        private final String message;

        ToastRunnable(Activity activity, String message) {
            this.activity = activity;
            this.message = message;
        }

        @Override
        public void run() {
            Toast.makeText(activity, message, Toast.LENGTH_LONG).show();
        }
    }

    static class JsEventRunnable implements Runnable {
        private final WebView webView;
        private final String jsonPayload;
        private final boolean clearCacheFirst;

        JsEventRunnable(WebView webView, String jsonPayload, boolean clearCacheFirst) {
            this.webView = webView;
            this.jsonPayload = jsonPayload;
            this.clearCacheFirst = clearCacheFirst;
        }

        @Override
        public void run() {
            if (webView == null) return;
            if (clearCacheFirst) {
                webView.clearCache(true);
            }
            String js = "if (window.__onAppUpdateEvent) { window.__onAppUpdateEvent("
                    + JSONObject.quote(jsonPayload) + "); }";
            webView.evaluateJavascript(js, null);
        }
    }

    static class GeoWebChromeClient extends WebChromeClient {
        private final MainActivity activity;

        GeoWebChromeClient(MainActivity activity) {
            this.activity = activity;
        }

        @Override
        public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback callback) {
            callback.invoke(origin, true, false);
        }

        @Override
        public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
            activity.openFileChooser(callback, params);
            return true;
        }
    }

    static class AppWebViewClient extends WebViewClient {
        private final MainActivity activity;

        AppWebViewClient(MainActivity activity) {
            this.activity = activity;
        }

        @Override
        public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
            Uri uri = request.getUrl();
            if (uri == null || !"https".equalsIgnoreCase(uri.getScheme()) || !APP_HOST.equalsIgnoreCase(uri.getHost())) {
                return null;
            }

            String relPath = uri.getPath();
            if (relPath == null || relPath.isEmpty() || "/".equals(relPath)) {
                relPath = "index.html";
            } else if (relPath.startsWith("/")) {
                relPath = relPath.substring(1);
            }

            if (relPath.contains("..") || relPath.contains("\\\\")) {
                return null;
            }

            try {
                InputStream stream = activity.openAppResourceStream(relPath);
                if (stream == null) {
                    return null;
                }
                String mime = getMimeType(relPath);
                String encoding = isTextMime(mime) ? "UTF-8" : null;
                Map<String, String> headers = new HashMap<String, String>();
                headers.put("Access-Control-Allow-Origin", "*");
                headers.put("Cache-Control", "no-cache, no-store, must-revalidate");
                return new WebResourceResponse(mime, encoding, 200, "OK", headers, stream);
            } catch (Exception e) {
                return null;
            }
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
            Uri uri = request.getUrl();
            if (uri == null) return false;
            String host = uri.getHost();
            if (APP_HOST.equalsIgnoreCase(host)) {
                return false;
            }
            try {
                Intent intent = new Intent(Intent.ACTION_VIEW, uri);
                activity.startActivity(intent);
                return true;
            } catch (Exception e) {
                return false;
            }
        }

        private static String getMimeType(String path) {
            String lower = path.toLowerCase();
            if (lower.endsWith(".html") || lower.endsWith(".htm")) return "text/html";
            if (lower.endsWith(".css")) return "text/css";
            if (lower.endsWith(".js")) return "application/javascript";
            if (lower.endsWith(".json")) return "application/json";
            if (lower.endsWith(".svg")) return "image/svg+xml";
            if (lower.endsWith(".png")) return "image/png";
            if (lower.endsWith(".jpg") || lower.endsWith(".jpeg")) return "image/jpeg";
            if (lower.endsWith(".ico")) return "image/x-icon";
            return "application/octet-stream";
        }

        private static boolean isTextMime(String mime) {
            return mime.startsWith("text/") || mime.equals("application/javascript")
                    || mime.equals("application/json") || mime.equals("image/svg+xml");
        }
    }

    static class AndroidBridge {
        private final MainActivity activity;

        AndroidBridge(MainActivity activity) {
            this.activity = activity;
        }

        @JavascriptInterface
        public boolean isAndroidApp() {
            return true;
        }

        @JavascriptInterface
        public String getAppInfo() {
            return activity.buildAppInfoJson();
        }

        @JavascriptInterface
        public void checkForUpdates(boolean silent) {
            activity.startUpdateCheckThread(silent);
        }

        @JavascriptInterface
        public String saveTextFile(String filename, String content, String mimeType) {
            try {
                byte[] bytes = content.getBytes(StandardCharsets.UTF_8);
                return activity.writeBytesToDownloads(filename, bytes, mimeType);
            } catch (Exception e) {
                return "ERR:" + e.getMessage();
            }
        }

        @JavascriptInterface
        public String saveBase64File(String filename, String base64Data, String mimeType) {
            try {
                String clean = base64Data;
                int commaIdx = clean.indexOf(',');
                if (commaIdx >= 0) {
                    clean = clean.substring(commaIdx + 1);
                }
                byte[] bytes = Base64.decode(clean, Base64.DEFAULT);
                return activity.writeBytesToDownloads(filename, bytes, mimeType);
            } catch (Exception e) {
                return "ERR:" + e.getMessage();
            }
        }
    }

    static class UpdateWorkerRunnable implements Runnable {
        private final MainActivity activity;
        private final boolean silent;

        UpdateWorkerRunnable(MainActivity activity, boolean silent) {
            this.activity = activity;
            this.silent = silent;
        }

        @Override
        public void run() {
            activity.performOtaUpdate(silent);
        }
    }

    File getOtaDir() {
        return new File(getFilesDir(), "webapp");
    }

    static int compareSemver(String a, String b) {
        if (a == null) a = "0.0.0";
        if (b == null) b = "0.0.0";
        String cleanA = a.startsWith("v") || a.startsWith("V") ? a.substring(1) : a;
        String cleanB = b.startsWith("v") || b.startsWith("V") ? b.substring(1) : b;
        String[] pa = cleanA.split("\\\\.");
        String[] pb = cleanB.split("\\\\.");
        for (int i = 0; i < 3; i++) {
            int va = i < pa.length ? parseIntSafe(pa[i]) : 0;
            int vb = i < pb.length ? parseIntSafe(pb[i]) : 0;
            if (va > vb) return 1;
            if (va < vb) return -1;
        }
        return 0;
    }

    private static int parseIntSafe(String s) {
        try {
            return Integer.parseInt(s.replaceAll("[^0-9]", ""));
        } catch (Exception e) {
            return 0;
        }
    }

    JSONObject readOtaVersionJson() {
        File verFile = new File(getOtaDir(), "version.json");
        if (!verFile.isFile()) return null;
        try {
            byte[] data = readStreamFully(new FileInputStream(verFile));
            return new JSONObject(new String(data, StandardCharsets.UTF_8));
        } catch (Exception e) {
            return null;
        }
    }

    boolean isOtaActive() {
        JSONObject ota = readOtaVersionJson();
        if (ota == null) return false;
        String otaVer = ota.optString("version", "");
        return compareSemver(otaVer, BUNDLED_VERSION) > 0;
    }

    String getActiveVersion() {
        JSONObject ota = readOtaVersionJson();
        if (ota != null) {
            String otaVer = ota.optString("version", "");
            if (compareSemver(otaVer, BUNDLED_VERSION) > 0) {
                return otaVer;
            }
        }
        return BUNDLED_VERSION;
    }

    String buildAppInfoJson() {
        try {
            JSONObject obj = new JSONObject();
            obj.put("platform", "android");
            obj.put("version", getActiveVersion());
            obj.put("bundledVersion", BUNDLED_VERSION);
            obj.put("bundledVersionCode", BUNDLED_VERSION_CODE);
            obj.put("otaActive", isOtaActive());
            return obj.toString();
        } catch (Exception e) {
            return "{\\"platform\\":\\"android\\",\\"version\\":\\"" + BUNDLED_VERSION + "\\"}";
        }
    }

    InputStream openAppResourceStream(String relPath) {
        if (isOtaActive()) {
            File otaFile = new File(getOtaDir(), relPath);
            if (otaFile.isFile()) {
                try {
                    return new FileInputStream(otaFile);
                } catch (Exception ignored) {
                }
            }
        }
        try {
            return getAssets().open(relPath);
        } catch (Exception e) {
            return null;
        }
    }

    void startUpdateCheckThread(boolean silent) {
        if (updateRunning) return;
        updateRunning = true;
        new Thread(new UpdateWorkerRunnable(this, silent), "OtaUpdateThread").start();
    }

    void performOtaUpdate(boolean silent) {
        try {
            String activeVer = getActiveVersion();
            String manifestUrl = UPDATE_MANIFEST_URL + "?t=" + System.currentTimeMillis();
            byte[] manifestBytes = downloadUrlBytes(manifestUrl);
            String manifestText = new String(manifestBytes, StandardCharsets.UTF_8);
            JSONObject remoteManifest = new JSONObject(manifestText);
            String remoteVersion = remoteManifest.optString("version", "");
            String notes = remoteManifest.optString("notes", "");
            String baseUrl = remoteManifest.optString("baseUrl", "https://raw.githubusercontent.com/korgangames/Did-You-Went-To-/main/");
            if (!baseUrl.endsWith("/")) {
                baseUrl = baseUrl + "/";
            }

            if (remoteVersion.isEmpty() || compareSemver(remoteVersion, activeVer) <= 0) {
                JSONObject res = new JSONObject();
                res.put("status", "up_to_date");
                res.put("version", activeVer);
                res.put("silent", silent);
                notifyJsUpdate(res.toString(), false);
                return;
            }

            JSONObject filesObj = remoteManifest.optJSONObject("files");
            if (filesObj == null || !filesObj.has("index.html") || !filesObj.has("app.js")) {
                throw new IOException("Invalid remote update manifest");
            }

            File stagingDir = new File(getFilesDir(), "webapp_tmp");
            deleteRecursive(stagingDir);
            if (!stagingDir.mkdirs() && !stagingDir.isDirectory()) {
                throw new IOException("Cannot create staging directory");
            }

            long ts = System.currentTimeMillis();
            Iterator<String> keys = filesObj.keys();
            while (keys.hasNext()) {
                String fname = keys.next();
                if (fname.contains("..") || fname.contains("/") || fname.contains("\\\\")) {
                    continue;
                }
                JSONObject meta = filesObj.optJSONObject(fname);
                String expectedSha = meta != null ? meta.optString("sha256", "") : "";

                byte[] fileBytes = null;
                if (!expectedSha.isEmpty()) {
                    InputStream existingIn = openAppResourceStream(fname);
                    if (existingIn != null) {
                        byte[] existingBytes = readStreamFully(existingIn);
                        if (expectedSha.equalsIgnoreCase(sha256Hex(existingBytes))) {
                            fileBytes = existingBytes;
                        }
                    }
                }

                if (fileBytes == null) {
                    fileBytes = downloadUrlBytes(baseUrl + fname + "?t=" + ts);
                    if (!expectedSha.isEmpty()) {
                        String actualSha = sha256Hex(fileBytes);
                        if (!expectedSha.equalsIgnoreCase(actualSha)) {
                            throw new IOException("Checksum mismatch for " + fname);
                        }
                    }
                }

                if (fileBytes.length == 0) {
                    throw new IOException("Empty asset downloaded: " + fname);
                }

                File outFile = new File(stagingDir, fname);
                FileOutputStream fos = new FileOutputStream(outFile);
                try {
                    fos.write(fileBytes);
                    fos.flush();
                } finally {
                    fos.close();
                }
            }

            // Write version.json last after all assets succeeded
            FileOutputStream verOut = new FileOutputStream(new File(stagingDir, "version.json"));
            try {
                verOut.write(manifestBytes);
                verOut.flush();
            } finally {
                verOut.close();
            }

            File liveDir = getOtaDir();
            File backupDir = new File(getFilesDir(), "webapp_old");
            deleteRecursive(backupDir);
            if (liveDir.exists()) {
                liveDir.renameTo(backupDir);
            }
            if (!stagingDir.renameTo(liveDir)) {
                if (backupDir.exists()) backupDir.renameTo(liveDir);
                throw new IOException("Could not finalize OTA update folder");
            }
            deleteRecursive(backupDir);

            JSONObject res = new JSONObject();
            res.put("status", "updated");
            res.put("version", remoteVersion);
            res.put("notes", notes);
            res.put("silent", silent);
            notifyJsUpdate(res.toString(), true);
        } catch (Exception e) {
            try {
                JSONObject err = new JSONObject();
                err.put("status", "offline");
                err.put("silent", silent);
                err.put("message", "Update check failed: " + e.getMessage());
                notifyJsUpdate(err.toString(), false);
            } catch (Exception ignored) {
            }
        } finally {
            updateRunning = false;
        }
    }

    private void notifyJsUpdate(String jsonPayload, boolean clearCacheFirst) {
        if (webView != null) {
            webView.post(new JsEventRunnable(webView, jsonPayload, clearCacheFirst));
        }
    }

    private static byte[] downloadUrlBytes(String urlStr) throws IOException {
        URL url = new URL(urlStr);
        HttpURLConnection conn = (HttpURLConnection) url.openConnection();
        conn.setInstanceFollowRedirects(true);
        conn.setConnectTimeout(7000);
        conn.setReadTimeout(15000);
        conn.setRequestProperty("Cache-Control", "no-cache");
        conn.setRequestProperty("User-Agent", "TurkeyTravelMap-Android/" + BUNDLED_VERSION);
        int code = conn.getResponseCode();
        if (code < 200 || code >= 300) {
            throw new IOException("HTTP " + code);
        }
        return readStreamFully(conn.getInputStream());
    }

    private static byte[] readStreamFully(InputStream is) throws IOException {
        ByteArrayOutputStream bos = new ByteArrayOutputStream();
        byte[] buf = new byte[16384];
        int n;
        try {
            while ((n = is.read(buf)) != -1) {
                bos.write(buf, 0, n);
            }
        } finally {
            is.close();
        }
        return bos.toByteArray();
    }

    private static String sha256Hex(byte[] data) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] digest = md.digest(data);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < digest.length; i++) {
                String hex = Integer.toHexString(0xff & digest[i]);
                if (hex.length() == 1) sb.append('0');
                sb.append(hex);
            }
            return sb.toString();
        } catch (Exception e) {
            return "";
        }
    }

    private static void deleteRecursive(File target) {
        if (target == null || !target.exists()) return;
        if (target.isDirectory()) {
            File[] children = target.listFiles();
            if (children != null) {
                for (int i = 0; i < children.length; i++) {
                    deleteRecursive(children[i]);
                }
            }
        }
        target.delete();
    }

    void openFileChooser(ValueCallback<Uri[]> callback, WebChromeClient.FileChooserParams params) {
        if (filePathCallback != null) {
            filePathCallback.onReceiveValue(null);
            filePathCallback = null;
        }
        filePathCallback = callback;

        boolean wantsImage = false;
        if (params != null) {
            String[] acceptTypes = params.getAcceptTypes();
            if (acceptTypes != null) {
                for (int i = 0; i < acceptTypes.length; i++) {
                    String t = acceptTypes[i];
                    if (t != null && t.toLowerCase().contains("image")) {
                        wantsImage = true;
                        break;
                    }
                }
            }
        }

        Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
        intent.addCategory(Intent.CATEGORY_OPENABLE);
        intent.setType(wantsImage ? "image/*" : "*/*");

        try {
            String title = wantsImage ? "Select City Photo" : "Select Travel Backup (.json)";
            startActivityForResult(Intent.createChooser(intent, title), FILE_CHOOSER_REQUEST_CODE);
        } catch (Exception e) {
            if (filePathCallback != null) {
                filePathCallback.onReceiveValue(null);
                filePathCallback = null;
            }
            runOnUiThread(new ToastRunnable(this, "Could not open file picker: " + e.getMessage()));
        }
    }

    String writeBytesToDownloads(String rawFilename, byte[] bytes, String mimeType) {
        String safeName = (rawFilename == null || rawFilename.trim().isEmpty())
                ? "turkey-travel-export.dat"
                : rawFilename.replaceAll("[^a-zA-Z0-9._-]", "_");
        String resolvedMime = (mimeType == null || mimeType.trim().isEmpty())
                ? "application/octet-stream"
                : mimeType;

        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                ContentValues values = new ContentValues();
                values.put(MediaStore.Downloads.DISPLAY_NAME, safeName);
                values.put(MediaStore.Downloads.MIME_TYPE, resolvedMime);
                values.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                ContentResolver resolver = getContentResolver();
                Uri uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
                if (uri == null) {
                    return "ERR:Could not create file in Downloads";
                }
                OutputStream os = resolver.openOutputStream(uri);
                if (os == null) {
                    return "ERR:Could not open output stream";
                }
                try {
                    os.write(bytes);
                    os.flush();
                } finally {
                    os.close();
                }
                runOnUiThread(new ToastRunnable(this, "Saved to Downloads/" + safeName));
                return "OK:Downloads/" + safeName;
            } else {
                // Permissionless Storage Access Framework fallback on Android 7-9
                pendingSaveBytes = bytes;
                pendingSaveFilename = safeName;
                Intent saveIntent = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                saveIntent.addCategory(Intent.CATEGORY_OPENABLE);
                saveIntent.setType(resolvedMime);
                saveIntent.putExtra(Intent.EXTRA_TITLE, safeName);
                startActivityForResult(saveIntent, SAVE_DOCUMENT_REQUEST_CODE);
                return "OK:Chosen Folder/" + safeName;
            }
        } catch (Exception e) {
            runOnUiThread(new ToastRunnable(this, "Save failed: " + e.getMessage()));
            return "ERR:" + e.getMessage();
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
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(true);
        settings.setAllowFileAccessFromFileURLs(false);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setGeolocationEnabled(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setUseWideViewPort(true);
        settings.setLoadWithOverviewMode(true);

        webView.addJavascriptInterface(new AndroidBridge(this), "AndroidBridge");
        webView.setWebViewClient(new AppWebViewClient(this));
        webView.setWebChromeClient(new GeoWebChromeClient(this));

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
                requestPermissions(
                        new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION},
                        LOCATION_PERMISSION_REQUEST_CODE
                );
            }
        }

        setContentView(webView);
        webView.loadUrl(APP_ORIGIN_URL);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == FILE_CHOOSER_REQUEST_CODE) {
            if (filePathCallback == null) {
                return;
            }
            Uri[] results = null;
            if (resultCode == Activity.RESULT_OK && data != null) {
                Uri dataUri = data.getData();
                if (dataUri != null) {
                    results = new Uri[]{dataUri};
                } else {
                    ClipData clipData = data.getClipData();
                    if (clipData != null && clipData.getItemCount() > 0) {
                        results = new Uri[clipData.getItemCount()];
                        for (int i = 0; i < clipData.getItemCount(); i++) {
                            results[i] = clipData.getItemAt(i).getUri();
                        }
                    }
                }
            }
            filePathCallback.onReceiveValue(results);
            filePathCallback = null;
        } else if (requestCode == SAVE_DOCUMENT_REQUEST_CODE) {
            if (resultCode == Activity.RESULT_OK && data != null && data.getData() != null && pendingSaveBytes != null) {
                try {
                    OutputStream os = getContentResolver().openOutputStream(data.getData());
                    if (os != null) {
                        try {
                            os.write(pendingSaveBytes);
                            os.flush();
                        } finally {
                            os.close();
                        }
                        Toast.makeText(this, "Saved " + (pendingSaveFilename != null ? pendingSaveFilename : "file"), Toast.LENGTH_LONG).show();
                    }
                } catch (Exception e) {
                    Toast.makeText(this, "Save failed: " + e.getMessage(), Toast.LENGTH_LONG).show();
                }
            }
            pendingSaveBytes = null;
            pendingSaveFilename = null;
        }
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
"""
    java_src = java_src.replace("__BUNDLED_VERSION__", app_version_name).replace("__BUNDLED_VERSION_CODE__", app_version_code)
    main_activity_path.write_text(java_src, encoding="utf-8")

    # 6. Copy web application assets (including version.json) into assets/ byte-for-byte
    asset_files = list(generate_version.OTA_FILES) + ["version.json"]
    for fname in asset_files:
        src_f = ROOT_DIR / fname
        if src_f.exists():
            dst_f = assets_dir / fname
            shutil.copy2(src_f, dst_f)
            print(f"  + Added asset: {fname} ({dst_f.stat().st_size:,} bytes)")

    # 7. Compile resources with aapt2
    compiled_res = BUILD_DIR / "compiled_res.zip"
    run_cmd(f'"{AAPT2}" compile --dir "{res_dir}" -o "{compiled_res}"', "Compiling Android resources (aapt2)")

    # 8. Link resources, manifest, and assets with aapt2
    unaligned_apk = BUILD_DIR / "unaligned.apk"
    run_cmd(
        f'"{AAPT2}" link --manifest "{manifest_path}" -I "{ANDROID_JAR}" '
        f'--min-sdk-version 24 --target-sdk-version 34 '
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

    # 13. Use persistent signing keystore (outside git repo) so future APK updates install in-place
    KEYSTORE_DIR.mkdir(parents=True, exist_ok=True)
    if not KEYSTORE_PATH.exists():
        run_cmd(
            f'"{KEYTOOL}" -genkeypair -v -keystore "{KEYSTORE_PATH}" -alias turkeymap '
            f'-keyalg RSA -keysize 2048 -validity 10000 -storepass turkeymap2026 -keypass turkeymap2026 '
            f'-dname "CN=TurkeyTravelMap, OU=KorganGames, O=KorganGames, L=Istanbul, ST=Istanbul, C=TR"',
            f"Generating persistent release signing key at {KEYSTORE_PATH}"
        )
    else:
        print(f"--> Reusing persistent signing keystore: {KEYSTORE_PATH}")

    # 14. Sign APK with apksigner
    run_cmd(
        f'"{APKSIGNER}" sign --ks "{KEYSTORE_PATH}" --ks-pass pass:turkeymap2026 '
        f'--key-pass pass:turkeymap2026 --out "{OUTPUT_APK}" "{aligned_apk}"',
        "Signing APK with v2/v3 signatures (apksigner)"
    )

    # 15. Verify signed APK
    verify_out = run_cmd(f'"{APKSIGNER}" verify --verbose "{OUTPUT_APK}"', "Verifying signed APK")
    print(verify_out.strip())

    print("\n" + "=" * 60)
    print(f"SUCCESS! Standalone Android APK v{app_version_name} created:")
    print(f"  Path: {OUTPUT_APK}")
    print(f"  Size: {OUTPUT_APK.stat().st_size / (1024*1024):.2f} MB ({OUTPUT_APK.stat().st_size:,} bytes)")
    print("=" * 60)

    # Cleanup temp build directory
    shutil.rmtree(BUILD_DIR, ignore_errors=True)


if __name__ == "__main__":
    main()
