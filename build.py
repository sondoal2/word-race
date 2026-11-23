# Builds index.html (GitHub / desktop) and artifact.html (claude.ai) from src/page.html + words.json
import json, os
root = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(root, "words.json"), encoding="utf-8"))
page = open(os.path.join(root, "src", "page.html"), encoding="utf-8").read()
assert "__WORDS__" in page
rules = json.load(open(os.path.join(root, "rules.json"), encoding="utf-8"))
known = json.load(open(os.path.join(root, "known.json"), encoding="utf-8"))
body = page.replace("__WORDS__", json.dumps(words, ensure_ascii=False)).replace("__RULES__", json.dumps(rules, ensure_ascii=False)).replace("__KNOWN__", json.dumps(known))
open(os.path.join(root, "artifact.html"), "w", encoding="utf-8").write(body)
head = '<!doctype html>\n<html lang="ar"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>\n'
open(os.path.join(root, "index.html"), "w", encoding="utf-8").write(head + body + "\n</body></html>\n")
print("built", len(words), "words")
