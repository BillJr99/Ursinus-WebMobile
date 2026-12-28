<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-coinflip.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The Peruvian Coin Flip: Trust Without a Referee

How can two people who do not trust each other flip a fair coin over the phone - or over a network - with no third party watching? Inspired by [CS Unplugged](https://raw.githubusercontent.com/uccser/cs-unplugged-classic/90578e4130f6ee9e53e20d551dec7512ad48296b/static/documents/activities/cryptographic-protocols/unplugged-17-cryptographic_protocols_0.pdf), this activity builds a commitment protocol from scratch.

**By the end of today you can:**

- Explain why naive remote coin flips fail when neither party trusts the other
- Design a commitment protocol that binds a choice before revealing it
- Connect commitment schemes to cryptographic hashing on the web

<details><summary>Speaker notes</summary>

This activity introduces the core problem of network security before we reach OAuth, TLS, and digital signatures: establishing trust between parties who cannot see what the other side is doing.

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

Give pairs five minutes before offering any hint. Listen for whether their protocol stops the flipper from changing the answer after hearing the guess. Follow-up: what must the other person be able to check afterward, and how do they check it?

</details>
