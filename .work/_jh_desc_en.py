# -*- coding: utf-8 -*-
"""Nội dung MÔ TẢ DÀI cho 8 clip TikTok "Tin nóng · Jensen Huang" — bản TIẾNG ANH.

Xem `.work/_jh_desc_vi.py` để biết vì sao viết lại (07/12/2026): bản cũ dùng
CHUNG một đoạn giải thích + một khối lưu ý cho cả 8 clip, nên nội dung không
khớp từng clip. Bản mới: mỗi clip có đoạn giải thích riêng + các ý chính riêng
+ nguồn riêng + lưu ý riêng.
"""

CLIPS = {
    "TK1": {
        "why": "This clip opens the file with exactly two lines. On 8 November 2026, Mr. Huang wrote to say he had been unfaithful to his wife. On 3 December 2026, he told the Senate he did not know Alice Huang was married. From that point the question in front of Congress stops being “was he wrong” and becomes “why did a man this sharp not ask one obvious question”.",
        "points": [
            "8 Nov 2026 — his own letter, “I was unfaithful to my wife”: a self-confession, not a press inference.",
            "3 Dec 2026 — Senate testimony: the relationship with Alice Huang, and his statement that he did not know she was married.",
            "Per the Wall Street Journal, her husband introduced the two of them — a press report, not confirmed by the parties.",
            "Two psychological readings: he did not ask because the answer would be unwelcome; or memory had already rearranged itself to be less damaging.",
        ],
        "src": "techcrunch.com — the 8 Nov letter and the case timeline · CNBC — Senate testimony 03/12/2026 · Wall Street Journal (via Yahoo Finance) · Benzinga",
        "note": "Mr. Huang has not been criminally charged. The relationship with Alice Huang is one he admitted to himself under oath. The Wall Street Journal report that her husband introduced the two of them is PRESS REPORTING, unconfirmed by the parties.",
        "q": "If you knew the answer would be uncomfortable, would you ask? 👇",
    },
    "TK2": {
        "why": "This clip is not about the mistake. It is about the motive. Dacher Keltner calls the pattern the power paradox: the more power you hold, the more you act on impulse rather than on what other people tell you. It is the frame for re-reading Mr. Huang's admission — and for asking the question nobody asks: can a company really say “no” to its own founder?",
        "points": [
            "Power lowers the capacity to listen, and it isolates whoever sits at the top.",
            "Very few people around someone at the top dare say “no”.",
            "The illusion of controllable risk: win big often, and you underestimate how much the next loss can take.",
            "Explaining a behavior is not excusing it — which is why the theory sits next to the facts, not over them.",
        ],
        "src": "techcrunch.com — the case timeline · CNBC — Senate testimony 03/12/2026 · Dacher Keltner, The Power Paradox (2016) — the psychological framework",
        "note": "The framework here is behavioral psychology, not a verdict. No finding has been made that Mr. Huang broke the law.",
        "q": "In your company, who can say “no” to the boss? 👇",
    },
    "TK3": {
        "why": "This clip goes after the skill large-company executives use most: compartmentalization — keeping the parts of life from touching each other. The three boxes on screen are family, company, and the private self. The question is not who was wrong but at what point a private choice stops being private.",
        "points": [
            "Compartmentalization: deep focus on work also keeps the parts of life from touching.",
            "Deliberate blindness: not asking the question whose answer might be unwelcome.",
            "In his position, a question not asked can affect the whole company.",
            "Which is why a private choice eventually carries public consequences.",
        ],
        "src": "techcrunch.com — the case timeline · CNBC — Senate testimony 03/12/2026 · the behavioral-psychology framework on compartmentalization and deliberate blindness",
        "note": "This clip is about a self-protective skill in work, not about bad intent. Compartmentalizing and not asking are common executive behavior, not evidence of wrongdoing.",
        "q": "Which boxes do you keep in your life — and do they still stay apart? 👇",
    },
    "TK4": {
        "why": "This is the only clip in the series that touches the espionage allegation. Because Alice Huang has not spoken publicly, the clip keeps the line drawn: two hypotheses presented as equals — real feelings, or a door chosen in advance — then stops at the only question worth asking right now: why decide the story before the facts arrive?",
        "points": [
            "Megaspeed in Singapore has been under investigation by the US and Singapore since October 2025.",
            "Per the New York Times, a US government memo alleges she is a Chinese intelligence asset — Mr. Huang says he does not believe it.",
            "Hypothesis one: real feelings — same industry, same professional language, same cultural background.",
            "Hypothesis two (if the allegation holds): those similarities were the door chosen in advance. No public evidence yet.",
        ],
        "src": "techcrunch.com — the Megaspeed case and the government memo (New York Times) · CNBC — Senate testimony 03/12/2026",
        "note": "Mr. Huang has not been criminally charged. The allegation that Alice Huang is a Chinese intelligence asset is an ALLEGATION in a US government memo (New York Times), not proven; Mr. Huang says he does not believe it. She has been concluded on nothing.",
        "q": "With no conclusion yet, do you pick the story you want to believe first? 👇",
    },
    "TK5": {
        "why": "This clip answers the most natural question: a secret kept for months — why did it break? The answer is not one big mistake but three pressures that accumulated: a person already under investigation, a famous person with almost no shadow left, and compartments that finally started to touch.",
        "points": [
            "Late October: the press reports the relationship; 8 November: he admits it.",
            "Reason one: Alice Huang and her company were already under investigation — when someone is watched, the people close to them surface too.",
            "Reason two: the famous have almost no shadow — one photograph in Taipei was enough to start the story.",
            "Reason three: the boxes began to touch — once a private matter enters a meeting room, it is no longer one person's secret.",
        ],
        "src": "techcrunch.com — the case timeline · CNBC — Senate testimony 03/12/2026 (Taipei photo, Reuters) · Benzinga",
        "note": "Mr. Huang has not been criminally charged. Alice Huang and her company have been under investigation since October 2025 — and that investigation has reached no conclusion.",
        "q": "In your own life, which boxes are starting to touch? 👇",
    },
    "TK6": {
        "why": "Eleven days, two decisions: Mr. Huang resigned on 12 November and was brought back on the 23rd. This clip asks the question nobody does: why did more than a hundred thousand signatures demand his return — and why did he leave, if not for the affair but for three layers of concern about security, governance and congressional pressure?",
        "points": [
            "12 Nov — the board accepted his resignation; eleven days later he was restored.",
            "He left over three layers of concern: security, governance, congressional pressure — not only the affair.",
            "The Stand with Jensen petition: 100,000+ signatures and a few thousand self-declared employees — not independently verified.",
            "Four reasons employees wanted him back: separating the private man from the leader · identity bound to the founder · fear of uncertainty · the halo effect.",
        ],
        "src": "techcrunch.com — the resignation and reinstatement dates · CNBC — Senate testimony 03/12/2026 · CBC — the Stand with Jensen petition (figures not verified) · Fortune — employee stock grants",
        "note": "Mr. Huang RESIGNED (accepted by the board); he was not fired. The signature count and the number of self-declared employees in the petition are figures that have not been independently verified.",
        "q": "If you were an employee, which reason would make you demand him back? 👇",
    },
    "TK7": {
        "why": "Two quotes from the Senate sit side by side: “You sold out your country” from Mr. Gallego, and the claim that Mr. Huang no longer has credibility from Mr. Ricketts. This clip takes no side. It explains why, on a television stage, one short blunt line travels further than ten careful ones — and why the two sides are asking two completely different questions.",
        "points": [
            "3 Dec 2026: he testified before the Senate and denied violating national security.",
            "Republican Senator Pete Ricketts says he no longer has credibility — per Newsweek.",
            "An apology that does not deflect blame tends to defuse the listener’s anger.",
            "The critics ask: did he endanger national security? The supporters ask: does the company need him?",
        ],
        "src": "CNBC — Senate testimony 03/12/2026 · Newsweek · Wall Street Journal (via Yahoo Finance)",
        "note": "Mr. Huang denied violating national security; no agency has concluded that he did. The quotes used here are verbatim from the hearing and are sourced.",
        "q": "Which matters more to you — national security, or the company? 👇",
    },
    "TK8": {
        "why": "The last clip delivers no news. It delivers three conditional scenarios, built from behavioral analysis rather than free speculation: which is most likely, which returns if the next hearings surface new information, and which he can choose himself. And the shared lesson: private compartments, once placed in a position of power, sooner or later touch.",
        "points": [
            "Scenario one (most likely): he stays, but power is shared out — Nvidia has added a chief compliance officer and a chief security officer.",
            "Scenario two: if the next hearings surface new information, the question of whether he should stay returns.",
            "Scenario three: within one to two years he steps down to an advisory role, writing the last chapter himself.",
            "For Alice Huang, everything depends on the investigation’s conclusion — and so far no conclusion has been reached about her.",
        ],
        "src": "techcrunch.com — the case timeline · CNBC — Senate testimony 03/12/2026 · Fortune — employee stock grants",
        "note": "This is a behavioral-analysis forecast, not news. For Alice Huang, everything depends on the conclusion of the investigation — and no conclusion has been reached.",
        "q": "Which scenario do you think is most likely? 👇",
    },
}
