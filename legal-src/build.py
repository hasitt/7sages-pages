import sys, json, re, os, markdown
os.makedirs("out", exist_ok=True)
vals = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
TPL = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · 7 Sages</title>
<link rel="stylesheet" href="legal.css">
</head>
<body><main>
<nav><a href="privacy.html">Privacy policy</a> · <a href="terms.html">Terms of use</a></nav>
{body}
</main></body></html>
"""
for name, title in [("privacy", "Privacy policy"), ("terms", "Terms of use")]:
    src = open(f"{name}.md").read()
    for k, v in vals.items():
        src = src.replace(f"[[{k}]]", v)
    body = markdown.markdown(src, extensions=["tables"])
    open(f"out/{name}.html", "w").write(TPL.format(title=title, body=body))
    left = sorted(set(re.findall(r"\[\[([A-Z ]+)\]\]", src)))
    print(name, "placeholders left:", left)
