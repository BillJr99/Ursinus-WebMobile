<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-digitalsignatures.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Public-Key Cryptography and Digital Signatures

How can someone encrypt a message to you using information anyone can see, yet only you can decrypt it? And how can you flip that same pair of keys around to prove a message truly came from you and was not tampered with?

**By the end of today you can:**

- Execute a physical public-key encryption protocol using CS Unplugged maps
- Distinguish encrypting with a recipient's public key from signing with a sender's private key
- Explain how digital signatures enforce authenticity and non-repudiation

<details><summary>Speaker notes</summary>

Materials are adapted from CS Unplugged (https://classic.csunplugged.org/public-key-encryption/) under CC BY-NC-SA 4.0. Make sure only the receiving partner peeks at the Private Map links!

</details>

## Model 1: Public-Key Cryptography

![Public Key Map from CSUnplugged](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/activity-digitalsignatures/csunplugged-public-map.png)

**Do:** Work in pairs:

1. Pick a secret integer you want to send securely to your partner.
2. Fill the nodes of the public map with integers that add up to your secret value.
3. Replace each node's number with the sum of itself plus the original values of all adjacent neighbor nodes.
4. Hand the resulting graph to your partner.
5. Your partner (and only your partner) opens [Private Map 1](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/activity-digitalsignatures/csunplugged-private-map.png), which highlights the dominating set of nodes whose values add directly back to your secret!

**Discuss:**

1. Could your partner recover the secret without the private map?
2. How did the highlighted subset recover the exact sum?
3. If every student had their own unique public/private map pair, how could you send data securely to anyone in the room?

<details><summary>Speaker notes</summary>

The private map is a perfect dominating set: every node in the graph is either in the highlighted set or adjacent to exactly one node in it, so summing the highlighted nodes counts every original node value exactly once. That mirrors asymmetric encryption: easy to lock with the public key, hard to unlock without the private key.

</details>

## Model 2: Digital Signatures

![Public Key Map 2 from CSUnplugged](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/activity-digitalsignatures/csunplugged-public-map2.png)

([Private Map 2](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/activity-digitalsignatures/csunplugged-private-map2.png))

**Discuss:**

1. If I encrypt something using someone's private map, who can decode it?
2. If I encrypt something using my own public map, who can decode it?
3. How could you use these maps to prove that a specific person actually sent a message (non-repudiation)?
4. How can you use this approach to verify that the message was not altered in transit?

**Do:** Trace both directions (confidentiality vs. digital signature) with your partner and state which key locks and which key unlocks in each case.

Materials shared by [CS Unplugged](https://classic.csunplugged.org/public-key-encryption/) under [CC BY-NC-SA 4.0](http://creativecommons.org/licenses/by-nc-sa/4.0/).

<details><summary>Speaker notes</summary>

Students often mix up which key goes first. Summarize clearly after they discuss: locking with the recipient's public key gives confidentiality (only they can unlock it); signing with the sender's private key (usually over a hash of the message) lets anyone verify with the sender's public key that only the sender could have produced it and that the content has not changed.

</details>
