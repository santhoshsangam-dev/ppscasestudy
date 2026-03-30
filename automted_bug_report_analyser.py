import re
from collections import Counter

# Sample bug reports (you can replace with file input)
bug_reports = [
    "App crashes when clicking login button. Critical issue!",
    "UI alignment is slightly off on homepage.",
    "Slow performance while loading dashboard.",
    "Data loss occurs when saving profile. Very serious bug.",
    "Typo in settings page.",
    "Application freezes randomly. High severity problem."
]

# Severity keywords
severity_keywords = {
    "Critical": ["crash", "data loss", "failure", "critical"],
    "High": ["freeze", "slow", "error", "serious"],
    "Medium": ["issue", "problem", "bug"],
    "Low": ["typo", "alignment", "minor"]
}

# Function to classify severity
def classify_severity(report):
    report_lower = report.lower()
    for level, keywords in severity_keywords.items():
        for word in keywords:
            if word in report_lower:
                return level
    return "Unknown"

# Function for basic sentiment analysis
def analyze_sentiment(report):
    negative_words = ["crash", "error", "fail", "slow", "loss", "freeze"]
    score = sum(word in report.lower() for word in negative_words)
    
    if score >= 2:
        return "Very Negative"
    elif score == 1:
        return "Negative"
    else:
        return "Neutral"

# Extract keywords
def extract_keywords(reports):
    words = []
    for report in reports:
        cleaned = re.findall(r'\b[a-zA-Z]+\b', report.lower())
        words.extend(cleaned)
    
    common_words = Counter(words).most_common(10)
    return common_words

# Analyze all reports
results = []

for report in bug_reports:
    severity = classify_severity(report)
    sentiment = analyze_sentiment(report)
    
    results.append({
        "report": report,
        "severity": severity,
        "sentiment": sentiment
    })

# Generate summary
severity_count = Counter([r["severity"] for r in results])
sentiment_count = Counter([r["sentiment"] for r in results])
keywords = extract_keywords(bug_reports)

# Output
print("\n--- Bug Analysis Report ---\n")

for r in results:
    print(f"Report: {r['report']}")
    print(f"Severity: {r['severity']}")
    print(f"Sentiment: {r['sentiment']}\n")

print("Severity Summary:", dict(severity_count))
print("Sentiment Summary:", dict(sentiment_count))
print("Top Keywords:", keywords)
