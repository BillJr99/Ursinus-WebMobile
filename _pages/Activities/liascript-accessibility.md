<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-accessibility.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Web Accessibility: Manual Review and WAVE Audits

Accessible web pages work for everyone - including people using screen readers, keyboard navigation, captions, or high-contrast displays. Today we compare a manual accessibility review against an automated audit with WAVE.

**By the end of today you can:**

- Spot common web accessibility barriers using the W3C WCAG 2.1 quick reference
- Run the WAVE accessibility tool on a web page and interpret its findings
- Explain what automated tools catch and what still needs human review

<details><summary>Speaker notes</summary>

I ran WAVE on these very course webpages and found multiple areas to improve. Accessibility habits pay off everywhere you build visual or digital materials - web apps, documents, and slide decks alike.

</details>

## Model 1: Manual Accessibility Review

Open the [W3C WCAG 2.1 Quick Reference](https://www.w3.org/WAI/WCAG21/quickref/) alongside a pair of "before" and "after" pages from the [W3C Before and After Demonstration](https://www.w3.org/WAI/demos/bad/).

**Do:** Inspect the "before" page by hand (try navigating with Tab only, check contrast, alt text, headings, and form labels) and list as many improvements as your team can find. Then compare against the "after" page.

**Discuss:**

1. Which accessibility problems stood out first on the "before" page?
2. How difficult would each item be to fix while building a page from scratch?
3. Were any of the items you identified fixed in the "after" page?

<details><summary>Speaker notes</summary>

Give teams five minutes on the "before" page before they click "after." Point out how cheap good habits are during development (alt attributes, semantic headings, labeled inputs, color contrast) compared to retrofitting them later.

</details>

## Model 2: Automated Review with WAVE

Now evaluate the same "before" and "after" pages from the [W3C Before and After Demonstration](https://www.w3.org/WAI/demos/bad/) using the [WAVE Accessibility Evaluation Tool](https://wave.webaim.org/) or the [WAVE browser extension](https://wave.webaim.org/extension/).

**Do:** Run WAVE on both pages and compare its report (errors, contrast errors, alerts) against your manual list from Model 1.

A full worked audit of a small page, with every finding and its fix and a recheck, is in the [worked accessibility audit tutorial](https://www.billmongan.com/Ursinus-WebMobile/Tutorials/A11yAudit).

**Discuss:**

1. Which deficiencies that you found by hand did WAVE also catch?
2. Did you find anything by hand that WAVE missed?
3. Did WAVE catch anything your team missed?

<details><summary>Speaker notes</summary>

Automated tools excel at mechanical checks (missing alt text, contrast ratios, empty links, unlabeled inputs), but only a human can tell whether alt text actually describes the image or whether heading order makes sense. Both together prepare students for the Accessibility lab. The worked tutorial runs the same loop on a made-up sign-up page, so a team that wants the steps can follow along.

</details>
