document.getElementById("checkBtn").addEventListener("click", async () => {

    let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

    let url = tab.url;
    document.getElementById("url").innerText = url;

    let score = 0;
    let domain;

    try {
        domain = new URL(url).hostname;
    } catch {
        document.getElementById("result").innerText = "Invalid URL";
        return;
    }

    // 1. Brand misuse
    const brands = ["amazon", "google", "paypal", "microsoft"];
    for (let brand of brands) {
        if (domain.includes(brand) && domain !== `www.${brand}.com`) {
            score++;
            break;
        }
    }

    // 2. Subdomains
    if (domain.split(".").length > 3) score++;

    // 3. Suspicious TLD
    const suspicious = [".xyz", ".club", ".top", ".online", ".site"];
    if (suspicious.some(tld => domain.endsWith(tld))) score++;

    // 4. IP address
    if (/^\d+\.\d+\.\d+\.\d+$/.test(domain)) score++;

    // 5. Hyphen
    if (domain.includes("-")) score++;

    // 6. Long URL
    if (url.length > 75) score++;

    // Output
    document.getElementById("score").innerText = "Score: " + score;

    let resultDiv = document.getElementById("result");

    if (score >= 2) {
        resultDiv.innerText = "Phishing Website Detected";
        resultDiv.className = "phishing";
    } else {
        resultDiv.innerText = "Safe Website";
        resultDiv.className = "safe";
    }
});
