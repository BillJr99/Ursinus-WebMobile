#!/usr/bin/env python3
"""Audit one HTML page for the problems a static check can find.

Usage: python3 audit.py PAGE.html

Each finding names the line and the WCAG rule it maps to:

  lang        <html> has no lang attribute
  title       the page has no <title> text
  img-alt     an image has no alt attribute
  link-text   a link or button has no text, label or image alt
  heading     no h1, more than one h1, or a skipped heading level
  label       a form field has no label, aria-label or title
  keyboard    a click handler on an element that cannot receive focus,
              or a positive tabindex that breaks the tab order
  contrast    a text and background pair below 4.5:1, AA for normal text

Standard library only. Contrast is checked on elements that declare both a
color and a background-color in their style attribute; external stylesheets
are not downloaded.
"""
import re
import sys
from html.parser import HTMLParser

FIELDS = {"input", "select", "textarea"}
NO_LABEL_TYPES = {"hidden", "submit", "button", "reset", "image"}
FOCUSABLE = {"button", "input", "select", "textarea", "summary", "iframe"}
HANDLERS = ("onclick", "onkeydown", "onkeypress", "onmousedown")
COLOR = re.compile(r"(?:^|;)\s*color\s*:\s*(#[0-9a-fA-F]{3,6})")
BACKGROUND = re.compile(
    r"(?:^|;)\s*background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,6})")


def luminance(color):
    color = color.lstrip("#")
    if len(color) == 3:
        color = "".join(channel * 2 for channel in color)
    channels = (int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))
    linear = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (linear(channel) for channel in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(foreground, background):
    a, b = luminance(foreground), luminance(background)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.findings = []
        self.lang = False
        self.title = ""
        self.in_title = False
        self.headings = []
        self.ids = {}
        self.labels_for = set()
        self.unlabeled = []
        self.in_label = 0
        self.stack = []

    def add(self, rule, message, line=None):
        self.findings.append((line or self.getpos()[0], rule, message))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and a.get("lang"):
            self.lang = True
        if tag == "title":
            self.in_title = True
        if tag == "img" and "alt" not in a:
            self.add("img-alt", "image has no alt attribute")
        if tag == "img" and a.get("alt") and self.stack:
            self.stack[-1][1] = True
        if tag in ("a", "button"):
            named = bool(a.get("aria-label") or a.get("title"))
            if tag == "a" and "href" not in a and "name" in a:
                named = True
            self.stack.append([tag, named])
        if len(tag) == 2 and tag[0] == "h" and tag[1] in "123456":
            self.headings.append((int(tag[1]), self.getpos()[0]))
        if "id" in a:
            self.ids[a["id"]] = self.ids.get(a["id"], 0) + 1
        if tag == "label":
            self.in_label += 1
            if a.get("for"):
                self.labels_for.add(a["for"])
        if tag in FIELDS and a.get("type", "").lower() not in NO_LABEL_TYPES:
            named = bool(a.get("aria-label") or a.get("aria-labelledby")
                         or a.get("title") or self.in_label)
            if not named:
                self.unlabeled.append((tag, a.get("id"), self.getpos()[0]))
        if tag == "a" and "href" in a:
            focusable = True
        elif tag in FOCUSABLE:
            focusable = True
        elif tag in ("audio", "video") and "controls" in a:
            focusable = True
        elif "tabindex" in a:
            focusable = True
        else:
            focusable = False
        if any(a.get(handler) for handler in HANDLERS) and not focusable:
            self.add("keyboard", f"<{tag}> has a click handler but cannot receive focus")
        if "tabindex" in a:
            try:
                if int(a["tabindex"]) > 0:
                    self.add("keyboard", f"<{tag}> has tabindex {a['tabindex']}, which breaks the tab order")
            except ValueError:
                pass
        style = a.get("style", "")
        foreground = COLOR.search(style)
        background = BACKGROUND.search(style)
        if foreground and background:
            value = ratio(foreground.group(1), background.group(1))
            if value < 4.5:
                self.add("contrast", f"{foreground.group(1)} on {background.group(1)} is {value:.2f}:1, below 4.5:1")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "label" and self.in_label:
            self.in_label -= 1
        if tag in ("a", "button") and self.stack and self.stack[-1][0] == tag:
            _, named = self.stack.pop()
            if not named:
                self.add("link-text", f"<{tag}> has no text or label")

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if data.strip() and self.stack:
            self.stack[-1][1] = True


def audit(text):
    page = Audit()
    page.feed(text)
    page.close()
    if not page.lang:
        page.add("lang", "<html> has no lang attribute")
    if not page.title.strip():
        page.add("title", "page has no title text")
    # A label can come after its field, so wait until the whole page is read.
    for tag, name, line in page.unlabeled:
        if name not in page.labels_for:
            page.add("label", f"{tag}#{name or '?'} has no label", line)
    h1 = [line for level, line in page.headings if level == 1]
    if not h1:
        page.add("heading", "page has no h1")
    elif len(h1) > 1:
        page.add("heading", f"page has {len(h1)} h1 headings")
    previous = 0
    for level, line in page.headings:
        if previous and level > previous + 1:
            page.add("heading", f"heading level jumps from h{previous} to h{level}", line)
        previous = level
    for value, count in page.ids.items():
        if count > 1:
            page.add("id", f"id {value} is used {count} times")
    return sorted(page.findings)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    text = open(argv[1], encoding="utf-8").read()
    findings = audit(text)
    for line, rule, message in findings:
        print(f"{argv[1]}:{line}: [{rule}] {message}")
    print(f"{argv[1]}: {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
