import os

ENTRY = """THE 12-MINUTE SWAP - fill 4 brackets, send in 60 seconds

SUBJECT - pick one:
1. {{first}}, quick {{pain}} fix?
2. Saw {{trigger}} at {{company}}
3. 12 min on {{metric}}?

OPENER (one true trigger, never "hope you're well"):
"{{first}} - saw {{trigger: new hire / funding / post / tool switch}}. Teams at that stage usually lose {{pain_number}} to {{pain}}. We helped {{similar_company}} cut it {{result}} in {{days}} days."

FORMULA: Trigger -> Cost -> Proof -> Ask. One pain, one number, one proof. Delete any sentence that could go to a competitor unchanged.

CTA (only one, two times + easy no):
"Worth 12 minutes Thu 10:10 or Fri 14:40 to see if it fits {{company}}? Reply 'close' and I'll disappear - no hard feelings, no sequence."

SWAP RULES: No trigger? Don't send. No number? You're guessing. Proof must match their size and industry. Follow up day 3 with a new trigger, day 7 with the 'close' line alone.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
