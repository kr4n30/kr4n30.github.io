---
doc: privacy
lang: en
title: Privacy policy
description: What data kr4n30's apps (Video to Frame and CheatBook) and this website process, why, on what legal basis and how to exercise your rights.
updated: 2026-12-01
version: '1.0'
summary:
  - label: Controller
    value: '{{owner.name}} · {{email}}'
  - label: What we don't do
    value: 'There are **no** accounts, we do **not** upload your videos or files, we do **not** sell data and we have **no** own servers holding personal data.'
  - label: What data is processed
    value: 'In the free version, Google processes the advertising ID, IP address and technical data to serve ads. With your permission, usage analytics. Always, technical crash reports and the purchase data handled by Google Play.'
  - label: Legal bases
    value: 'Your **consent** (personalised ads and analytics), **contract** (Premium) and **legitimate interest** (crashes and fraud prevention).'
  - label: Recipients
    value: 'Google (AdMob, Firebase, Google Play) and GitHub (hosting of this website). Transfers to the US under the Data Privacy Framework and standard contractual clauses.'
  - label: Your rights
    value: 'Access, rectification, erasure, objection, restriction, portability and withdrawing consent in each app under **Settings → Privacy options** or by writing to {{email}}. You can complain to the Spanish DPA (AEPD).'
  - label: More information
    value: 'Keep reading (second layer) or see [how to delete your data](/en/delete-data/).'
history:
  - version: '1.0'
    date: 2026-12-01
    changes: 'Published on kr4n30.tech. A single layered policy for all apps and the website, in Spanish and English.'
---

## 1. Who the controller is

| Item                      | Details                       |
| ------------------------- | ----------------------------- |
| Controller                | {{owner.name}}                |
| Tax ID (NIF)              | {{owner.taxId}}               |
| Address                   | {{owner.address}}             |
| E-mail (also for privacy) | [{{email}}](mailto:{{email}}) |

This policy applies to the Android apps published on Google Play under the developer name **kr4n30** (currently **Video to Frame** and **CheatBook**) and to this website, {{domain}}. We have not appointed a Data Protection Officer because this activity does not require one (Art. 37 GDPR and Art. 34 of the Spanish LOPDGDD).

## 2. The essentials: your files never leave your phone

- **No accounts.** We never ask you to sign up, nor for your name or e-mail, to use the apps.
- **Video to Frame processes videos only on your device.** It only accesses the video you pick with the system photo picker (no permission to read your whole gallery) and never uploads it anywhere. Captures are stored in the app's private storage and, only if you export them, in your gallery (`Pictures/VideoToFrame`).
- **CheatBook** stores your favourites, collectible progress and map markers on your phone. They never leave your device.
- **We have no own servers** holding user data. The data described below is processed by the providers (mainly Google) that power ads, purchases and analytics.
- Android backup may include the app's preferences (for example, theme or Premium status) if you have it enabled; Video to Frame excludes your captures from it.

## 3. What data is processed, why and on what legal basis

| Processing                                  | Data                                                                                                                          | Purpose                                                                                 | Legal basis                                                                                                                                                                                    | Retention                                                                                                          |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Ads** (free version only) · Google AdMob  | Advertising ID, IP address, approximate location derived from the IP, technical device data, ad interactions, SDK diagnostics | Serve and measure ads, cap frequency, prevent fraud and, if you agree, personalise them | **Consent** (Art. 6(1)(a) GDPR and Art. 22(2) of the Spanish LSSI) to store or read information on the device and for personalised ads. Without consent, Google may serve limited ads (see §5) | As set by Google as controller; see its policy                                                                     |
| **Consent** · Google UMP (TCF v2.2)         | Your choices (TC string) stored on the phone                                                                                  | Remember and prove your choices                                                         | **Legal obligation** to be able to demonstrate consent (Arts. 6(1)(c) and 7(1) GDPR)                                                                                                           | Until you change them or clear the app's data                                                                      |
| **Usage analytics** · Firebase Analytics    | Usage events (e.g. capture, export, Premium screen view), app instance ID, device model and OS version, approximate country   | Learn which features are used to improve them                                           | **Consent** (Art. 6(1)(a) GDPR). **Off** until you accept                                                                                                                                      | 14 months maximum                                                                                                  |
| **Crash reports** · Firebase Crashlytics    | Stack trace, device model, OS and app version, Crashlytics installation ID                                                    | Detect and fix bugs                                                                     | **Legitimate interest** in a working app (Art. 6(1)(f) GDPR). No advertising ID or usage data                                                                                                  | 90 days                                                                                                            |
| **Premium purchases** · Google Play Billing | Product ID, purchase state, order number and purchase token. **Never** your card                                              | Activate, keep and restore Premium                                                      | **Performance of a contract** (Art. 6(1)(b) GDPR)                                                                                                                                              | While Premium lasts plus legal (tax and consumer) periods                                                          |
| **Purchase verification** · Play Integrity  | Device and app integrity verdict, purchase token                                                                              | Prevent fake purchases                                                                  | **Legitimate interest** in preventing fraud (Art. 6(1)(f) GDPR)                                                                                                                                | Only for the check. **Not active today**; if we enable it, we will update this policy                              |
| **Ratings** · Play In-App Review            | Handled by Google Play; the app does not receive your rating or comment                                                       | Let you rate the app without leaving it                                                 | **Legitimate interest** (Art. 6(1)(f) GDPR); posting a review is your choice                                                                                                                   | As per Google Play                                                                                                 |
| **Contact**                                 | What you write to us and your e-mail                                                                                          | Reply to you and handle your rights                                                     | **Consent** and, for rights requests, **legal obligation** (Art. 6(1)(a) and (c) GDPR)                                                                                                         | Until the request is resolved and then, blocked, for the limitation period of possible liabilities (up to 3 years) |
| **This website** · GitHub Pages             | IP address, date and time, requested page and browser (server logs)                                                           | Serve the website and protect it from abuse                                             | **Legitimate interest** in security (Art. 6(1)(f) GDPR)                                                                                                                                        | As set by GitHub; see its statement                                                                                |

**Legitimate interest balancing:** crash reports and fraud prevention are needed for the app to work safely, use technical and pseudonymous data, are never used for advertising and have minimal impact on your privacy. You can still **object** by writing to us (§9).

## 4. App permissions

| Permission                                     | Why                                                                      | Apps           |
| ---------------------------------------------- | ------------------------------------------------------------------------ | -------------- |
| Internet and network state                     | Ads, purchases, analytics and, in CheatBook, downloading content updates | All            |
| Google Play Billing (`BILLING`)                | Buy and restore Premium                                                  | All            |
| Advertising ID (`AD_ID`)                       | Ads only. With Premium, AdMob is not started                             | All            |
| Notifications (`POST_NOTIFICATIONS`), optional | Show export progress. If you deny it, the app works the same             | Video to Frame |

The apps do **not** request location, contacts, camera, microphone or full-gallery permissions.

## 5. Advertising, consent and profiling

- **First launch:** in the European Economic Area, the UK and Switzerland you will see Google's consent form (UMP), certified for **IAB TCF v2.2**. You can **accept**, **reject** or **choose** by purpose and vendor. Rejecting is as easy as accepting.
- **Until you decide**, analytics stay off and the app applies Google Consent Mode set to "denied".
- **If you reject**, Google may show you **limited ads**: they do not use identifiers or device storage for advertising, although Google needs your IP address to deliver them and prevent fraud.
- **Profiling:** if you accept personalised ads, Google and its advertising partners may build an interest profile to choose ads. **We do not build profiles** or take automated decisions with legal effects on you (Art. 22 GDPR).
- **Changing your choice:** at any time in each app under **Settings → Privacy options**. Withdrawing consent does not affect earlier processing.
- **Advertising ID:** you can delete or reset it in **Android Settings → Privacy → Ads** (or **Google → All services → Ads**, depending on the device).
- **Premium:** if you buy Premium, the app does not start AdMob and shows no ads.

## 6. Recipients and processors

- **Google Ireland Limited** (Gordon House, Barrow Street, Dublin 4, Ireland): AdMob and Google Play act as **independent controllers** under [Google's controller-controller data protection terms](https://business.safety.google/controllerterms/). Firebase acts as a **processor** under its [data processing terms](https://firebase.google.com/terms/data-processing-terms).
- **GitHub, Inc.** (88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA) hosts this website on GitHub Pages and logs visitors' IP addresses for security. More in the [GitHub privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- We will only disclose data to authorities when the law requires it.

More information: [how Google uses data from partner apps](https://policies.google.com/technologies/partner-sites), [Google advertising](https://policies.google.com/technologies/ads) and [Firebase privacy](https://firebase.google.com/support/privacy).

## 7. International transfers

Google and GitHub may process data in the **US**. Both participate in the **EU-US Data Privacy Framework**, covered by a European Commission adequacy decision (10 July 2023, Art. 45 GDPR). They also use the Commission's **standard contractual clauses** (Art. 46(2)(c) GDPR). The EU General Court upheld the Framework in 2025; an appeal is pending before the Court of Justice (case C-703/25 P). If this changes, we will update this policy.

## 8. Children

The apps are not directed at children under **14**, the minimum age to consent to data processing in Spain (Art. 7 LOPDGDD). If you are a parent or guardian and believe a child has given us data, write to us and we will delete it.

## 9. Your rights

You can exercise your rights of **access, rectification, erasure, objection, restriction and portability**, and **withdraw your consent**, by writing to [{{email}}](mailto:{{email}}) with the subject "Data protection". It is free.

- We will reply within **one month**, extendable by two more months for complex requests; if so, we will tell you within the first month (Art. 12(3) GDPR).
- As there are no accounts, to find data processed by Google we may ask for the identifier the app shows under **Settings → Privacy options**. We will never ask for more data than needed.
- If you think we have not handled your request properly, you can complain to the **Spanish Data Protection Agency** (C/ Jorge Juan 6, 28001 Madrid · [www.aepd.es](https://www.aepd.es)) or to your local authority.

Step-by-step deletion: [Delete data](/en/delete-data/).

## 10. Security

The apps' communications with Google are encrypted (HTTPS/TLS) and this website is served only over HTTPS. Files you create with the apps stay in the app's private storage, protected by Android, unless you export them. We apply data minimisation: if a feature doesn't need a piece of data, it isn't collected.

## 11. Third-party links

The apps and this website link to third-party services, such as Google Play and, in CheatBook, community resources such as maps. When you open them, their owners process your data under their own policies, which we recommend reading.

## 12. Changes to this policy

If we change this policy, we will update the date and version above and the change history. If the change is significant or affects your consent, we will tell you in the app and, if needed, ask for your consent again.
