# 🔍 Phishing Detector Browser Extension

A lightweight browser extension (Manifest V3) that detects phishing websites using heuristic rules.

## 📁 Extension Files

- **manifest.json** — Extension configuration
- **popup.html** — UI when clicking extension icon
- **popup.js** — Core detection logic with 6 rules
- **style.css** — Styling for the popup
- **content.js** — Content script (optional, for future enhancements)

## 🚀 Installation Instructions

### Step 1: Open Chrome Extensions Page
```
chrome://extensions/
```

### Step 2: Enable Developer Mode
- Click the **Developer Mode** toggle in the top-right corner

### Step 3: Load Unpacked Extension
- Click **Load unpacked**
- Navigate to this folder (`/Users/shouryakhandelwal/VS Code/PapaSavesYouExtension`)
- Select it

### Step 4: Verify Installation
- You should see "Phishing Detector" in your extensions list
- Look for the extension icon in your Chrome toolbar

## ▶️ How to Use

1. **Open any website**
2. **Click the Phishing Detector extension icon**
3. **Click "Check Current Website"**
4. **View Results:**
   - URL of current page
   - Risk Score (0-6)
   - Status: ✅ Safe or ⚠️ Phishing Detected

## 🧠 Detection Rules (Score System)

| Rule | Score | Triggers When |
|------|-------|---|
| Brand Misuse | +1 | Domain contains known brand name but isn't official |
| Excessive Subdomains | +1 | More than 3 domain levels (e.g., `sub.sub.domain.com`) |
| Suspicious TLD | +1 | Ends with `.xyz`, `.club`, `.top`, `.online`, `.site` |
| IP Address | +1 | Domain is an IP address instead of text |
| Hyphen in Domain | +1 | Contains `-` character |
| Long URL | +1 | URL exceeds 75 characters |

**Phishing Threshold:** Score ≥ 2 = ⚠️ Phishing Detected

## ⚠️ Limitations

This extension:
- Uses **rule-based detection only** (no machine learning)
- Does **NOT** validate SSL certificates
- Does **NOT** check DNS records
- Does **NOT** access threat intelligence databases
- Should be used as an **educational tool**, not sole security measure

## 🔥 Future Enhancements

Possible improvements:
- Auto-detection on page load
- Warning page overlay
- Integration with Google Safe Browsing API
- Risk meter visualization
- Detailed breakdown of triggered rules

## 📝 License

Free to use and modify.
