"""English captions (SRT) for ep. 014 (FTX): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep014.py -> episodes/publish/014-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep014_full.timeline.json")))
MAXC = 80

SHOW = [("Six billion dollars", "$6 billion"), ("Five hundred and forty-six million dollars", "$546 million"), ("Five hundred and forty-three million", "$543 million"), ("sixteen thousand, eight hundred and seventy-one dollars", "$16,871"),
        ("seventeen thousand seven hundred dollars", "$17,700"), ("fourteen point five and sixteen point three billion dollars", "$14.5 and $16.3 billion"),
        ("eight point seven billion dollars", "$8.7 billion"), ("nine point nine billion dollars", "$9.9 billion"),
        ("eight point nine billion dollars", "$8.9 billion"), ("two point one billion dollars", "$2.1 billion"),
        ("two point three billion", "$2.3 billion"), ("one point three billion", "$1.3 billion"),
        ("five hundred and forty-six million dollars", "$546 million"), ("five hundred and forty-three million", "$543 million"),
        ("five hundred million dollars", "$500 million"), ("five hundred million", "$500 million"),
        ("two hundred and forty million dollars", "$240 million"), ("sixty-five billion dollars", "$65 billion"),
        ("six billion dollars", "$6 billion"), ("eight billion dollars", "$8 billion"), ("eleven billion dollars", "$11 billion"),
        ("one billion dollars", "$1 billion"), ("a billion dollars", "$1 billion"), ("two billion dollar fund", "$2 billion fund"),
        ("thirty million", "$30 million"), ("a hundred million", "$100 million"), ("twenty thousand", "$20,000"),
        ("fifty thousand", "$50,000"), ("a thousand dollars", "$1,000"), ("eight billion", "$8 billion"),
        ("a hundred and five per cent", "105%"), ("a hundred and twenty", "120%"), ("a hundred per cent", "100%"),
        ("seventy-two hours", "72 hours"), ("twenty-five years", "25 years"), ("seven and a half years", "7.5 years"),
        ("fourteen months", "14 months"), ("the eighth of November, 2022", "8 November 2022"),
        ("the eighth of January, 2027", "8 January 2027"), ("the second of November", "2 November"),
        ("the eleventh of November", "11 November"), ("On the eighth,", "On 8 November,"), ("allow negative", "\u201callow negative\u201d")]

def chunks(text):
    for a, b in SHOW:
        text = text.replace(a, b)
    text = text.replace("J.P. ", "J.P.\u00a0")
    out = []
    for s in re.split(r"(?<=[.?!])\s+", text.strip()):
        while len(s) > MAXC:
            cut = [m.end() for m in re.finditer(r",\s", s) if 20 < m.end() < len(s) - 10]
            if not cut:
                break
            k = min(cut, key=lambda c: abs(c - len(s) / 2))
            out.append(s[:k].strip()); s = s[k:].strip()
        out.append(s)
    out = [c.replace("\u00a0", ". ") for c in out if c]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= 48:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged

cues = []
for b in tl["beats"]:
    if b["kind"] == "vo":
        cs = chunks(b["text"]); tot = sum(len(c) for c in cs); t0 = b["start"]; span = b["end"] - b["start"]
        for c in cs:
            dt = span * len(c) / tot; cues.append((t0, t0 + dt, c)); t0 += dt

def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

with open(os.path.join(ROOT, "episodes/publish/014-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
