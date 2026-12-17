<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-coinflip.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The Peruvian Coin Flip: Trust Without a Referee

How can two people who do not trust each other flip a fair coin over the phone - or over a network - with no third party watching? Inspired by [CS Unplugged](https://classic.csunplugged.org/wp-content/uploads/2014/12/unplugged-17-cryptographic_protocols_0.pdf), this activity builds a commitment protocol from scratch.

**By the end of today you can:**

- Explain why naive remote coin flips fail when neither party trusts the other
- Design a commitment protocol that binds a choice before revealing it
- Connect commitment schemes to cryptographic hashing on the web

<details><summary>Speaker notes</summary>

Before we talk about OAuth, TLS, and digital signatures, let's feel the core problem of network security: establishing trust between parties who cannot see what the other side is doing.

</details>

## Model 1: Flipping a Coin Remotely

Try flipping a coin with a partner across the room (or using a simple coin-flip script):

```javascript
// https://stackoverflow.com/questions/32302066/coin-toss-with-javascript-and-html
function flipCoin() {
    return (Math.floor(Math.random() * 2) === 0) ? "heads" : "tails";
}
```

Imagine you flip the coin at your desk, and your partner calls "heads" or "tails" over the phone. Nothing stops you from lying about how the coin landed after hearing their guess.

**Discuss:**

1. How can you verify the coin toss result that your partner obtained so that you can be sure both your guess and the flip were fair?
2. How might [this phone book](https://www.blackbaud.com/files/customreports/PhoneDirectory_web.pdf) help?

**Do:** With your partner, invent a step-by-step protocol using the phone book so that neither side can cheat, and test it for two rounds.

<details><summary>Speaker notes</summary>

Give pairs five minutes before hinting at the phone book's one-way lookup property: finding a phone number from a name is fast, while finding a name from a phone number (or last digit) is hard. One person picks a name with an even or odd phone number and announces only the phone number (or last digits); the partner guesses even or odd; then the first person reveals the name so the partner can verify it in the book. That is a physical hash commitment!

</details>
