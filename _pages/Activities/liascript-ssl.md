<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-ssl.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Secure Sockets Layer (SSL / TLS) and HTTPS

Plain HTTP sends every header, cookie, and password in clear text. SSL/TLS combines digital certificates (for identity) with symmetric session keys (for fast encryption) to protect HTTPS traffic.

**By the end of today you can:**

- Explain the roles of certificate chains and Certificate Authorities (CAs)
- Generate a self-signed certificate and attach it to a Node.js Express HTTPS server
- Distinguish how asymmetric keys and symmetric keys are used during an SSL/TLS handshake

<details><summary>Speaker notes</summary>

This builds directly on Digital Signatures. Students generate a self-signed cert in class, wire it to Express, and see firsthand why the browser warns them when no trusted CA signed the certificate.

</details>

## Model 1: Adding HTTPS to a Node.js Service

Look at how Express binds an HTTPS server using a private key and certificate chain:

```javascript
const express = require('express');
const https = require('https');
const fs = require('fs');

const app = express();

// Usual routes
app.get('/test', (req, res) => {
    res.send("Hello World!");
});

const sslOptions = {
    key: fs.readFileSync('./private_key.pem'),
    cert: fs.readFileSync('./certificate_chain.pem'),
    ca: [
        fs.readFileSync('./cert_authority.cer')
    ],
    ciphers: [
        "ECDHE-RSA-AES128-SHA256",
        "DHE-RSA-AES128-SHA256",
        "AES128-GCM-SHA256",
        "HIGH",
        "!MD5",
        "!aNULL"
    ].join(':'),
};

const httpsServer = https.createServer(sslOptions, app);
httpsServer.listen(8443, () => {
    console.log("HTTPS Running");
});
```

(Omit a parallel cleartext `http.createServer` listener in production so traffic cannot bypass HTTPS.)

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FRESTfulServiceExample.zip&title=RESTfulServiceExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Generate a self-signed certificate with OpenSSL, attach `private_key.pem` and `certificate_chain.pem` to a Node.js HTTPS server, and open `/test` over `https://`:

```bash
openssl genrsa -out private_key.pem
openssl req -new -key private_key.pem -out csr.pem
openssl x509 -req -days 9999 -in csr.pem -signkey private_key.pem -out certificate_chain.pem
```

**Discuss:**

1. What is an SSL Certificate Chain?
2. What is a Certificate Authority (CA)?
3. Did your browser show a warning when you loaded your self-signed HTTPS endpoint, and why?

<details><summary>Speaker notes</summary>

Point out that self-signed certificates still encrypt the connection, but the browser warns you because nobody in its built-in trust store vouched for your identity. Also remind students never to commit private_key.pem to Git.

</details>

## Model 2: Signing a Public Key by a Certificate Authority

![Public Key Certificate Diagram](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/PublicKeyCertificateDiagram_It.svg)

Image: Giaros ([CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/)).

**Discuss:** Although anyone can self-sign a certificate, why is it more authoritative to have a trusted third-party Certificate Authority validate your identity and sign your public key?

**Do:** Open the padlock icon in your browser on any HTTPS site and inspect its certificate chain from leaf certificate up to the root CA.

<details><summary>Speaker notes</summary>

Anyone on the network could self-sign a certificate claiming to be your bank. A CA checks domain control (or organization identity) before signing, and browsers ship with a curated list of trusted root CAs to verify that signature chain.

</details>

## Model 3: SSL Handshake and Encryption

Read [SSL Certificates HOWTO: How It Works](https://tldp.org/HOWTO/SSL-Certificates-HOWTO/x64.html).

**Discuss:** Is the public/private key pair from the SSL certificate actually used to encrypt the application data sent between client and server? Why or why not? If not, what is used instead?

**Do:** Sketch the two phases of an HTTPS connection: (1) verifying identity and agreeing on a session key, and (2) encrypting HTTP requests and responses.

<details><summary>Speaker notes</summary>

Public-key crypto is computationally expensive, so TLS uses it only during the handshake to authenticate the server and establish a shared symmetric session key (such as AES-GCM), which then encrypts the actual HTTP traffic quickly.

</details>
