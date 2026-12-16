# 🇹🇷 Turkey Travel Map & Journey Log

<p align="center">
  <img src="icon.svg" width="108" height="108" alt="Turkey Travel Map Logo" />
</p>

<p align="center">
  <strong>An interactive desktop &amp; web application to track, visualize, and timeline your journeys, vacations, work trips, and residencies across Turkey's 81 provinces and Northern Cyprus (87 total cities &amp; districts).</strong>
</p>

<p align="center">
  <a href="https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.exe">
    <img src="https://img.shields.io/badge/Download%20for%20Windows-TurkeyTravelMap.exe_(1.93MB)-2563eb?style=for-the-badge&logo=windows&logoColor=white" alt="Download Windows Executable" />
  </a>
  <a href="https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.apk">
    <img src="https://img.shields.io/badge/Download%20for%20Android-TurkeyTravelMap.apk_(0.81MB)-3ddc84?style=for-the-badge&logo=android&logoColor=black" alt="Download Android APK" />
  </a>
  <a href="https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.mobileconfig">
    <img src="https://img.shields.io/badge/Install%20for%20iOS-Safari%20PWA%20%2F%20Profile-000000?style=for-the-badge&logo=apple&logoColor=white" alt="Install on iOS" />
  </a>
  <a href="https://github.com/korgangames/Did-You-Went-To-/releases/latest">
    <img src="https://img.shields.io/badge/GitHub-Releases-10b981?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Releases" />
  </a>
  <img src="https://img.shields.io/badge/Version-v1.9.6-f59e0b?style=for-the-badge" alt="Version 1.9.6" />
  <img src="https://img.shields.io/badge/License-MIT-64748b?style=for-the-badge" alt="MIT License" />
</p>

---

## 📥 Quick Download & Installation

Turkey Travel Map is designed to be **completely accessible, private, and effortless to run on mobile and desktop**. Choose the option that fits your device:

| Platform / Method | Download / Link | Size & Details |
| :--- | :--- | :--- |
| **🤖 Android (APK)** | [**⬇️ Download TurkeyTravelMap.apk**](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.apk) | **0.81 MB** · Target SDK 34 (Android 7–15) · Built-in OTA auto-update, photo picker, Downloads JSON Backup/Restore |
| **🍏 iOS (iPhone & iPad)** | [**📥 Profile (.mobileconfig)**](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.mobileconfig) or Safari **"Add to Home Screen"** | Full-screen Apple Web Clip / PWA · Custom high-res home screen icon |
| **🪟 Windows (Standalone)** | [**⬇️ Download TurkeyTravelMap.exe**](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.exe) | **1.93 MB** · Single-file standalone executable · Built-in OTA auto-update & persistent local storage (`port 47832`) |
| **🌐 Web Browser (Any OS)** | Clone / Download repo & double-click [`index.html`](./index.html) | Runs **100% offline** in Chrome, Edge, Firefox, Safari (macOS / Linux / Windows) |
| **📱 Progressive Web App (PWA)** | Open via HTTPS (GitHub Pages) & tap **"Add to Home Screen"** | **Zero APK security warnings** · Network-first offline caching (`sw.js`) & touch gestures |
| **💻 Local Server (Dev)** | `python -m http.server 8080` or `npx serve .` | Navigate to `http://localhost:8080/index.html` |

### 🤖 Running on Android (`TurkeyTravelMap.apk`):
1. **Download** [`TurkeyTravelMap.apk`](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.apk) directly on your Android phone or tablet (Android 7.0 – 15+).
2. Tap the downloaded file in your notification panel or Downloads folder and tap **Install**.
   - **If Google Play Protect prompts**: Tap **More details (*Diğer ayrıntılar*)** &rarr; **Install anyway (*Yine de yükle*)**.
   - **If on Samsung One UI 6+**: Temporarily toggle off **Auto Blocker (*Otomatik Engelleyici*)** under *Settings &rsaquo; Security and privacy* during this one-time install (then turn it back on).
   - **No Reinstalls Needed Afterward**: Once installed, tap **`🔄 Update`** inside the app anytime—all future app, map, and UI updates download directly over HTTPS inside the app with zero APK re-installs or security re-approvals!
3. **Highlights**:
   - **Built-In OTA In-App Auto-Updater**: Checks [`version.json`](https://github.com/korgangames/Did-You-Went-To-/raw/main/version.json), downloads only changed web assets with SHA-256 verification, and reloads inside the app without touching your saved data.
   - **Native File & Gallery Picker**: Upload trip photos from your Android gallery and restore `.json` backups seamlessly.
   - **Direct Downloads Export**: **`💾 Backup`** (`.json`) and **`📸 Export Image`** (`.png`) save cleanly into **Downloads** (`MediaStore.Downloads` on Android 10+ / Storage Access Framework on Android 7–9 — zero storage permissions required).
   - **Cross-Device PC ↔ Android Saves**: Export a `.json` backup on Windows and restore it on Android (or vice versa)—all visits, dates, notes, custom colors, and embedded photos transfer intact.

### 🍏 Running on iOS (iPhone & iPad):
- **Method A — Safari Home Screen (Recommended)**:
  1. Open Turkey Travel Map in **Safari** on your iPhone or iPad.
  2. Tap the **Share** button (<span style="font-size:1.1rem;">⎙ / ⬆️</span>) in Safari's bottom toolbar.
  3. Scroll down and tap **"Add to Home Screen"** (<span style="font-size:1rem;">➕</span>), then tap **Add**.
  4. Launches as a full-screen standalone iOS app with a custom high-resolution app icon.
- **Method B — Apple Configuration Profile**:
  1. Download [`TurkeyTravelMap.mobileconfig`](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.mobileconfig).
  2. Open iOS **Settings** > **Profile Downloaded** > Tap **Install**.

### 🚀 Running the Windows Executable (`TurkeyTravelMap.exe`):
1. **Download** [`TurkeyTravelMap.exe`](https://github.com/korgangames/Did-You-Went-To-/raw/main/TurkeyTravelMap.exe) from the link above or from the [Latest Release](https://github.com/korgangames/Did-You-Went-To-/releases).
2. **Double-click** the downloaded file.
3. **Enjoy!**
   - **Zero dependencies & Built-in OTA Auto-Update**: Launches on fixed loopback port `47832` (preserving saves forever) and checks GitHub automatically on startup so UI & map updates apply via **`🔄 Update`** without re-downloading the `.exe`.

---

## 🎉 What's New in v1.9.6 (Latest Release)

### 📅 1. Chronological Date Gradient Coloring Mode (`🎨 Categories` ↔ `📅 Date Gradient`)
- **Earliest-to-Latest Gradient**: Visualize your travel history over time! Switch the new sliding-pill toggle alongside `[🗺️ Atlas Map | 🌍 Geographic Map]` to color cities smoothly from **Green** (earliest visit date) through **Amber/Yellow** (mid-timeline) to **Red** (most recent visit date), scaled relative to your timeline span.
- **First-Visit Rule for Multi-Visit Cities**: Cities you visited multiple times automatically use their **earliest (first) recorded visit date** as their chronological color anchor.
- **Live Date Gradient Legend & Tooltips**: The floating map legend swaps cleanly to show your earliest & latest visit dates and color bar, while province hover tooltips highlight each city's first visit date and visit count. Undated visited cities display a clean neutral hatch pattern.

### 🛰️ 2. Real Satellite & Relief Terrain in Geographic Map
- **Real Terrain Imagery**: Upgraded Leaflet **Geographic Map** from flat vector tiles to high-resolution **🛰️ Satellite Terrain** (Esri World Imagery + Crisp Place Labels) and **🏔️ Physical Relief** (Esri Topographic Terrain), alongside light/dark **🗺️ Street Map**, selectable via the top-right layer control (`L.control.layers`).
- **Translucent Province Overlays & Sync Fix**: Lowered polygon opacity (`0.36–0.44` visited, `0%` unvisited) so mountain ranges, coastlines, and lakes shine directly underneath city borders, and fixed map layer synchronization across theme, timeline edit, and Date Gradient updates (`maxZoom: 18`).

---

## 🎉 Earlier Highlights (v1.9.5)

### 🛡️ 1. Android 14+ Installation Fixes & Security Hardening
- **Explicit SDK Targeting (`minSdkVersion="24"`, `targetSdkVersion="34"`)**: Fixed missing `<uses-sdk>` in `AndroidManifest.xml` (which previously caused Android 14/15 PackageInstaller to reject installation even after user approval and injected unwanted `READ_PHONE_STATE` / legacy storage permissions).
- **Zero Unnecessary Permissions**: Manifest now requests only `INTERNET`, `ACCESS_FINE_LOCATION`, and `ACCESS_COARSE_LOCATION` (`uses-feature` marked `required="false"`).
- **Virtual HTTPS Origin (`https://app.turkeymap.local/`)**: Replaced `file:///android_asset/` and permissive file-URL WebView flags with `shouldInterceptRequest`, eliminating scanner false positives while preserving HTTPS secure context for GPS and PNG canvas export.
- **Crisp Multi-Density Icons**: Generated native launcher icons across `mdpi`, `hdpi`, `xhdpi`, `xxhdpi`, and `xxxhdpi` (`supports-any-density="true"`).

### 🔄 2. Built-In In-App OTA Auto-Updater (Android APK & Windows EXE)
- **Zero-Reinstall Updates**: Both `TurkeyTravelMap.apk` and `TurkeyTravelMap.exe` now check [`version.json`](https://github.com/korgangames/Did-You-Went-To-/raw/main/version.json) automatically (or when clicking **`🔄 Update`** in the header), download only changed assets with SHA-256 verification, and show an **`✨ Apply Now`** banner that reloads in-place without uninstalling, losing saves, or repeating security approvals.
- **GitHub Pages Ready (`.github/workflows/pages.yml`)**: Enables one-click zero-warning Chrome/Safari PWA installation once GitHub Pages is switched to GitHub Actions.

---

## 🎉 Earlier Highlights (v1.9.4 & v1.9.3)

### 🤖 1. Full Native Android APK Bridge (Backup/Restore, Photo Uploads & In-Place Updates)
- **Native File & Gallery Picker (`onShowFileChooser`)**: Uploading city photos from your Android gallery and importing `.json` backups via **`📂 Restore`** now launch Android's native system picker inside the standalone APK.
- **Direct Downloads Export (`AndroidBridge`)**: **`💾 Backup`** (JSON) and **`📸 Export Image`** (PNG) write directly to your phone's public **Downloads** folder using Android `MediaStore.Downloads` (Android 10+) and legacy Downloads fallback (Android 7–9), with native toast confirmation.
- **Cross-Device PC ↔ Android Save Compatibility**: Existing `.json` backups from Windows/Web restore cleanly on Android (and vice versa) with all visits, `Lived in` date precisions, photos, Polaroid captions, and Fill City framing preserved.
- **Persistent Signing Keystore**: `build_apk.py` now uses a persistent release keystore outside git so future APK releases install in-place without clearing your saved map data.
- **Touch & Mobile Polish**: Prevented sticky hover-zoom states on touchscreens (tapping Polaroids opens the Photo Lightbox cleanly), hid the redundant `Mobile / Install` header button when already inside the Android APK, and added responsive `< 768px` phone header/toolbar/modal styling.

### 🏠 2. Flexible Date Precision for "Lived in" Time Windows (v1.9.3)
- Both **"When did you move in?"** and **"When did you leave?"** now support **Exact Day**, **Month & Year**, **Year Only**, and **Undated** precisions—matching the "Visited" section and supporting mixed ranges like `September 2017 → 2021` or `Undated + Current Home 🏠`.

---

## 🎉 Earlier Highlights (v1.9.2 & v1.9.1)

### 📲 1. Android Standalone APK & iOS Mobile Install Options
- **Dedicated Android APK (`TurkeyTravelMap.apk`)**:
  - Full-featured standalone Android app package of just **0.64 MB** (668 KB).
  - Built with Android SDK 34, AndroidX, and Java 8 bytecode compatibility, signed with v1/v2/v3 signatures.
  - Features offline WebView, hardware acceleration, Android back-button navigation, and GPS location permissions for "Find My Province".
- **iOS Web Clip Profile & Apple PWA**:
  - Apple Mobile Configuration Profile (`TurkeyTravelMap.mobileconfig`) with embedded base64 high-resolution Apple Touch Icon.
  - Configured with `apple-mobile-web-app-capable`, `apple-mobile-web-app-status-bar-style`, and standalone display for a true app-like experience on iPhone and iPad.
- **Interactive In-App Mobile / Install Modal (`#mobile-install-modal`)**:
  - Pinned `📲 Mobile / Install` button in the top navigation bar.
  - Platform detection auto-selects the appropriate platform tab (`🤖 Android`, `🍏 iOS`, or `🪟 Windows & PC`).
  - One-click direct downloads for `.apk`, `.mobileconfig`, and `.exe`, plus one-click "Add to Home Screen" trigger.
- **Offline PWA Service Worker (`sw.js`)**:
  - Cache-first strategy for instant subsequent loads, offline travel logging, and background asset pre-caching.

### 🗺️ 1. Multi-Method Photo Coexistence per City & Clean Fill In
- **Clean Province Boundary Fill**: Removed the redundant empty circular frame / badge from the "Fill In" option. When a photo is set to fill the city, the province boundary itself cleanly textures the entire polygon with zero obstructive circular badges floating in the center.
- **Coexisting Photo Styles**: Styles are now selected **per visit** (`photoStyle: 'fill' | 'polaroid' | 'circle'`). A single city can now have a clean boundary fill photo **AND** Polaroid pins (with handwritten captions and 500% hover zoom) and/or Circular pins floating on top!
- **Single-Fill Constraint**: Enforces that at most 1 photo per city can be the active boundary fill at a time. Assigning "Fill City" to a visit automatically transitions any prior fill photo in that city to a Polaroid pin.
- **City Drawer Presentation Badges**: The City Drawer now displays clear presentation badges (`🗺️ Boundary Fill`, `📸 Polaroid`, `⚪ Circular`) on each visit entry.

---

## 🎉 What's New in v1.9.0

### 📸 1. Polaroid Custom Handwritten Notes & Captions
- When choosing the **Polaroid** photo style, you can now write a personalized handwritten caption (e.g. `"Kaleiçi Old Town ⛵"`, `"Cappadocia Sunset 🎈 2024"`) in the City Drawer (`#visit-polaroid-note`).
- Rendered across the bottom white chin of the Polaroid snapshot on the map in authentic cursive handwriting (`Caveat`, `Segoe Script`, cursive fallback).
- Auto-balances font size dynamically based on caption length so your memories fit legibly.

### 🔍 2. 500% Polaroid Hover Magnification (5x Zoom)
- Hovering over any Polaroid snapshot on the map smoothly magnifies it by **500%** (expanding from ~`40px` to ~`193px` width) with deep photographic drop shadows.
- Automatically brings the hovered card to the top of the map layer on `mouseenter` so it floats above neighboring cities without clipping.
- Stack count badge smoothly fades out during hover to present a clean, unblemished photograph.
- Optimized SVG layer order ensures province labels always sit cleanly underneath the magnified photo card.

### 🎯 3. Interactive Photo Fill Framing & Alignment (Pan & Rotate)
- When using the **Fill City** photo style, you can now customize which part of the photo is visible inside the irregular shape of any province!
- **Live Silhouette Mask Preview (`#fill-preview-svg`)**: An interactive preview box in the drawer shows the province's exact boundary outline with high-contrast interior and dimmed context surround.
- **Direct Drag-to-Pan**: Click/touch and drag directly on the preview box to position the photo.
- **Fine-Tuning Controls**:
  - `↔ Pan X`: `-100%` to `+100%` horizontal offset
  - `↕ Pan Y`: `-100%` to `+100%` vertical offset
  - `🔍 Zoom`: `50%` to `300%` scale
  - `🔄 Rotate`: `-180°` to `+180°` rotation slider with quick `↺ -90°`, `↻ +90°`, and `Reset` buttons.
- Full-canvas SVG pattern mapping (`1000 × 500`) eliminates pattern tiling or edge wrap-around artifacts.
- Custom framing persists per visit and synchronizes seamlessly with the multi-photo rotating roaster.

### 🔄 4. Zero-Jitter Roaster Centroid Badges (Bug Fix)
- Decoupled CSS hover scaling from SVG centroid translation using an inner group (`.map-photo-roaster-badge-inner`).
- Completely resolves the 60 fps rapid vibration/flickering bug when hovering over rotating roaster badges on cities with boundary photo fills.

### 🗓️ 5. Direct Edit Navigation from Travel Log
- Clicking `✏️ Edit` on any timeline card in the right sidebar now opens the City Drawer immediately in edit mode with all dates, notes, and photos populated.

---

## ✨ Full Feature Overview

### 🗺️ Dual Map Engine (Offline Vector Atlas & Geographic Satellite)
- **High-Performance SVG Vector Map**: Pre-projected from official GeoJSON boundaries covering Turkey's 81 provinces and Northern Cyprus (KKTC) 6 administrative districts (87 total entities).
- **Satellite Terrain, Physical Relief & Street Mode**: Toggleable Leaflet basemap layers with **Satellite Imagery**, **Physical Relief**, **Place Labels overlay**, and **CARTO Basemaps** (`voyager` in Light mode, `dark_all` in Dark mode) with translucent province overlays.
- **Chronological Date Gradient View**: Smoothly color visited provinces from green (first trip) to red (latest trip) across both Atlas Map and Geographic Map via the toolbar sliding-pill toggle.
- **Labels Toggle**: Show or hide province license plate numbers (01–81) and KKTC district codes.

### 🎨 Distinct Pattern & Harmonized Color Categories
- **🏠 Lived in**: High-priority **royal indigo & golden diamond crosshatch mesh** pattern.
- **🎨 Visited (Leisure / Vacation)**: Unique, vibrant solid colors with a `🎲 Re-roll Color` customizer.
- **📐 Visited for Work**: Crisp $45^\circ$ diagonal striped hatch pattern with harmonized background tints.
- **⚬ Passed Through (Transit / Road Trip / Airport)**: Clean polka-dot matrix pattern.
- **Deterministic Seeded Randomization**: Province plate numbers seed distinct hues (`(plate * 37) % 360`) ensuring neighboring provinces never clash.

### 🏠 Comprehensive Residency Tracking ("Lived in")
- **Date Range Mode**: Specify exact moved-in and moved-out dates.
- **"I currently still live here" Toggle**: Mark a city as your ongoing current home.
- **Duration Mode**: Or record `"I lived there for 4 years"` / `"18 months"` without needing exact calendar dates.

### 📷 City Photos & 3 Selectable Display Styles
- In-browser HTML5 Canvas image compression (max 550px, ~35KB) embedded into local state.
- **⚪ Circular Pin (`circle`)**: Centroid circular bubble with camera badge and satellite bubbles for earlier trips.
- **📸 Polaroid (`polaroid`)**: Tilted snapshot stack with handwritten note chin and 500% hover zoom.
- **🗺️ Fill City (`fill`)**: Photo textures the entire province boundary polygon with custom pan/rotate framing and an automatic rotating roaster (cycles every 3.2s).
- **Full-Screen Lightbox**: Click any photo pin or badge to view high-resolution photos with dates and stories.

### 🗓️ Chronological Timeline & Drag-and-Drop Placement
- Record multiple visits to the same city across different years.
- **Precision Rounding**: Supports **Exact Day** (`YYYY-MM-DD`), **Month & Year** (`YYYY-MM`), **Year Only** (`YYYY`), or **Undated**.
- **Drag & Drop Undated Cards**: Drag undated visits directly between dated visits in the timeline. Uses an interpolated timestamp algorithm so placement persists across reloads and sort order flips.

### 📊 Exploration Statistics & Search
- Real-time exploration progress (`X / 87` cities and districts, percentage badge, and stacked 4-color category progress bar).
- Quick search bar on the toolbar to jump directly to any province or KKTC district by name or plate/code.
- Full 87-entity directory with status tags.

### ◀️ Collapsible Right Sidebar
- Collapse/minimize the entire sidebar to the right edge with `#sidebar-collapse-btn` (`❯`) or keyboard shortcuts (`[` / `]` / `Ctrl+B`).
- Provides a full-width, immersive map canvas.
- Floating expand tab (`◀ 🗓️ Travel Log (14)`) keeps visit counts visible while collapsed.

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `[` or `]` or `Ctrl+B` | **Toggle Right Sidebar** (Collapse / Expand) |
| `Escape` | **Close Drawer / Lightbox** |
| `+` / `-` | **Zoom In / Zoom Out** on Map |
| `0` | **Home Position** (Reset Map Pan & Zoom) |

---

## 📁 Repository Structure

```
├── TurkeyTravelMap.exe      # Standalone single-file Windows executable (1.93MB, zero install)
├── TurkeyTravelMap.apk      # Standalone signed Android APK (0.81MB, Target SDK 34 + OTA auto-update)
├── build_exe.py            # Automated Windows native compiler script (uses csc.exe)
├── index.html              # Main HTML markup, modals, drawer, and layout
├── style.css               # Complete styling, CSS variables, dark/light themes, animations
├── app.js                  # Application logic, state store, canvas compression, map engine
├── icon.svg                # Master scalable vector app icon (512x512)
├── favicon.svg             # High-contrast browser tab SVG favicon
├── manifest.json           # Progressive Web App (PWA) manifest
├── generate_icons.py       # Automated 4x supersampled icon generator for PNG/ICO assets
├── icon-512.png            # High-resolution 512x512 app icon
├── icon-192.png            # Standard 192x192 mobile app icon
├── apple-touch-icon.png    # 180x180 iOS home screen icon
├── favicon-32x32.png       # 32x32 browser tab icon
├── favicon.ico             # Windows multi-size desktop icon (16, 32, 48px)
├── turkey-data.js          # Pre-projected SVG geometry, centroids, and GeoJSON for 87 cities & districts
├── turkey-provinces.json   # Raw WGS84 GeoJSON source for Turkey's 81 provinces
├── kktc_districts_raw.json # Raw WGS84 GeoJSON source for Northern Cyprus (KKTC) 6 districts
├── build_full_map_data.py  # Map projection & compilation script generating turkey-data.js
├── RELEASE_NOTES.md        # Comprehensive changelog tracking all versions
├── README.md               # Project documentation & user guide
├── .gitignore              # Standard gitignore
├── .github/                # GitHub CI/CD workflows
│   └── workflows/
│       └── build-release.yml # Automated single-executable release builder
└── design/                 # Complete App Design documentation
    ├── ARCHITECTURE.md     # System architecture, projection math, rendering pipeline
    ├── UI_UX_SPECIFICATION.md # Visual design, color palette, SVG pattern specs, layouts
    ├── DATA_MODEL.md       # JSON schemas for visits, settings, and exports
    └── ROADMAP.md          # Future milestones, planned features, and backlog
```

---

## 🛠️ Building the Executable from Source

To compile `TurkeyTravelMap.exe` yourself on Windows:
```bash
python build_exe.py
```
This uses Windows native Microsoft .NET C# compiler (`csc.exe`) included with Windows and embeds all 13 application assets into the standalone `.exe` in ~1 second.

---

## 📄 License
MIT License. Free to use, adapt, and share. Developed for travelers exploring Turkey and Northern Cyprus.
