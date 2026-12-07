"""English translations of the generated legal documents."""


def generate_english(doc, owner, email, minimum_age):
    def english_doc(*args, **kwargs):
        doc(*args, **kwargs, lang="en")

    english_doc(
        "/vandalz/privacidad/cuentas/", "Privacy policy (with accounts)", "VANDALZ",
        icon="shield", robots='\n<meta name="robots" content="noindex">',
        subtitle="Draft for when accounts become available",
        extra_top='<p class="note warn"><strong>Draft.</strong> This version will apply when VANDALZ introduces accounts and the Hall of Fame. The <a href="/vandalz/privacidad/">current privacy policy</a> applies today.</p>\n',
        intro="""<p>This policy explains what personal data the <strong>VANDALZ</strong> Android app and this website process, why we use it, and what rights you have. The General Data Protection Regulation (GDPR) and Spanish Organic Law 3/2018 (LOPDGDD) apply.</p>
<div class="note"><strong>In brief:</strong> You can play as a guest without providing personal data. Your sketches stay on your phone. We store your email address, username, and uploaded artwork only if you create an account. We do not sell your data, show ads, or use your GPS.</div>""",
        sections=[
            ("Data controller", f"""<ul>
<li><strong>Controller:</strong> {owner}</li>
<li><strong>Contact:</strong> {email}</li>
<li><strong>Country:</strong> Spain</li></ul>
<p>You can contact us with any questions about your data.</p>"""),
            ("What data we process", """<h3>If you play as a guest</h3>
<p>We do not create an account or send your sketches online. Your Black Book is stored only on your device and is deleted when you uninstall the app.</p>
<h3>If you create an account</h3>
<div class="table-scroll"><table>
<tr><th>Data</th><th>Purpose</th></tr>
<tr><td>Email address and password (encrypted), or your Google account (email address and identifier)</td><td>Create your account and sign in</td></tr>
<tr><td>Username (your writer name)</td><td>Identify you in the Hall of Fame. It is public</td></tr>
<tr><td>Artwork: layers, textures, thumbnails, locations, and dates</td><td>Save your online Black Book and publish your artwork if you choose</td></tr>
<tr><td>Likes, comments, and votes</td><td>Hall of Fame social features. Comments and usernames are public</td></tr>
<tr><td>Reports and moderation decisions</td><td>Keep the community safe</td></tr>
<tr><td>Technical data (IP address, device and app identifiers, error logs)</td><td>Security, abuse prevention, and service operation</td></tr>
</table></div>
<h3>Location and weather</h3>
<p>VANDALZ <strong>does not request location permission or use GPS</strong>. To position the sun and moon, the app estimates a location based on the country associated with your language or your time zone, <strong>on your device only</strong>. The app gets weather for the city where the scene is set, never your own, from Open‑Meteo. The service receives your IP address as any website would.</p>"""),
            ("Purposes and legal bases", """<ul>
<li><strong>Providing the service</strong> (accounts, online Black Book, publishing, and commenting): performance of the contract you accept under the <a href="/vandalz/terminos/">Terms</a> (GDPR Article 6(1)(b)).</li>
<li><strong>Security, fraud prevention, and moderation:</strong> our legitimate interest in protecting users and the service (GDPR Article 6(1)(f)), and compliance with legal obligations such as the Digital Services Act (GDPR Article 6(1)(c)).</li>
<li><strong>Replying to your messages:</strong> your request and our legitimate interest.</li>
</ul>
<p>We do not use your data for advertising, build commercial profiles, or make automated decisions with legal effects on you.</p>"""),
            ("Who we share data with", """<p>We do not sell or transfer your data. The following providers process it on our behalf:</p>
<ul>
<li><strong>Google Firebase</strong> (Google Ireland Ltd. and Google LLC): sign-in (Authentication), database (Firestore), and files (Storage). <a href="https://firebase.google.com/support/privacy">Firebase privacy information</a>.</li>
<li><strong>Sign in with Google:</strong> if you use it, Google provides your email address and identifier. <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.</li>
<li><strong>Open‑Meteo:</strong> weather data. It receives only the city where the scene is set and your IP address. <a href="https://open-meteo.com/en/terms">Open‑Meteo terms</a>.</li>
<li><strong>Google Play:</strong> app downloads and updates, subject to Google's policy.</li>
</ul>
<p>Any user can see what you publish in the Hall of Fame, including your artwork, username, and comments. We may also disclose data to authorities when required by law.</p>"""),
            ("International transfers", """<p>Google may process data outside the European Economic Area, for example in the United States. These transfers rely on the EU–US Data Privacy Framework and the European Commission’s standard contractual clauses.</p>"""),
            ("How long we keep data", """<ul>
<li><strong>Account, artwork, likes, and votes:</strong> for as long as you have an account. We remove them when you delete it (see <a href="/vandalz/eliminar-cuenta/">Delete account</a>).</li>
<li><strong>Comments:</strong> we keep them so conversations remain intact, with “deleted user” in place of your username.</li>
<li><strong>Username:</strong> we reserve it to prevent impersonation and keep no other data associated with it.</li>
<li><strong>Backups:</strong> deleted automatically within 90 days.</li>
<li><strong>Reports and moderation:</strong> up to one year, or longer if needed for legal proceedings.</li>
</ul>"""),
            ("Your rights", f"""<p>You can exercise your rights of <strong>access, rectification, erasure, objection, restriction, and portability</strong> at any time by contacting {email}. We will respond within one month.</p>
<p>If you believe we have mishandled your data, you can complain to the <a href="https://www.aepd.es">Spanish Data Protection Agency</a>.</p>"""),
            ("Minors", f"""<p>You must be at least <strong>{minimum_age} years old</strong> to create an account, or meet your country's minimum age for consent if it is higher. Younger players can play as guests without an account. If we discover an account belonging to a player below that age, we will delete it. Parents and guardians who believe their child created an account can contact us.</p>"""),
            ("Security", """<p>Connections are encrypted through HTTPS. Firebase manages passwords in encrypted form, and database rules prevent other users from reading your private artwork or layers.</p>"""),
            ("This website", """<p>GitHub Pages hosts kr4n30.github.io. The site uses no advertising. It only uses Google Analytics (through Firebase) if you accept it in the cookie notice; see the <a href="/aviso-legal/#s5">legal notice</a> for details. GitHub may log your IP address for security purposes under its <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">privacy statement</a>.</p>"""),
            ("Changes", """<p>If this policy changes, we will update the date above. We will notify you in the app if the change is significant.</p>"""),
        ],
    )

    english_doc(
        "/vandalz/terminos/", "Terms and conditions", "VANDALZ", icon="scale",
        extra_top='<p class="note">Accounts, the online Black Book, and the Hall of Fame will arrive in a future version. The sections that cover those features will apply when they become available.</p>\n',
        intro=f"""<p>These terms govern the use of <strong>VANDALZ</strong> (“the app”), offered by {owner} (“we”). By using the app, you accept these terms. If you disagree with them, do not use the app.</p>
<div class="note warn"><strong>Important:</strong> VANDALZ is a fictional game. We do not promote or support painting on public or private property without permission, which may be a crime or an offence in Spain. Paint in the app or on legal walls.</div>""",
        sections=[
            ("The service", """<p>The app lets you paint graffiti in 3D locations and save sketches in a Black Book. With an account, you can also save them in the cloud, publish them in the Hall of Fame, like posts, and comment. You can play as a guest without an account. We may change, improve, or remove features.</p>"""),
            ("Minimum age", f"""<p>To create an account, you must be at least <strong>{minimum_age} years old</strong> or meet the minimum age for consent in your country if it is higher. If you are a minor, use the app with your parents’ or guardians’ knowledge.</p>"""),
            ("Your account", """<ul>
<li>You can sign up with an email address and password or with your Google account. Your information must be accurate, and you are responsible for keeping your sign-in details confidential.</li>
<li>Your <strong>username is unique, public, and cannot be changed</strong>. Do not impersonate people or brands or use offensive names.</li>
<li>Your account is personal. Do not sell or share it.</li>
<li>You can delete your account at any time in the app or on <a href="/vandalz/eliminar-cuenta/">this page</a>.</li>
</ul>"""),
            ("Your content", """<ul>
<li>You <strong>own the artwork you create</strong>. We claim no ownership of it.</li>
<li>Your artwork is <strong>private by default</strong>. It becomes public only if you decide to publish it in the Hall of Fame.</li>
<li>By publishing artwork or a comment, you grant us a royalty-free, worldwide, non-exclusive licence to host it and display it in the app and in VANDALZ promotional materials (such as store screenshots) while it remains published. The licence ends when you unpublish the content or delete your account, except for copies already distributed in promotional materials.</li>
<li>Other users can view your published artwork. They cannot download or remix its layers.</li>
<li>You confirm that you have the right to publish what you upload and that it complies with the <a href="/vandalz/normas/">Community rules</a>.</li>
</ul>"""),
            ("Conduct and moderation", """<p>You must follow the <a href="/vandalz/normas/">Community rules</a>. We may remove content, restrict features, or suspend or close accounts that break the rules. We will tell you why and how to appeal unless the law prevents us from doing so.</p>"""),
            ("App intellectual property", """<p>The app, its code, locations, logos, music, and design belong to kR4N30 or its licensors. We grant you a personal, non-exclusive, non-transferable licence to use the app on your devices. You may not copy, decompile, or resell it, or use cheats or programs that change how it works.</p>"""),
            ("Price", """<p>The app is free. If paid content becomes available later, such as Pro locations, purchases will go through Google Play under its terms. We will inform you of the price in advance.</p>"""),
            ("Availability and liability", """<p>We aim to keep the app working well, but provide it “as is” without a guarantee of uninterrupted or error-free operation. Back up anything important. For guests, sketches are stored only on the phone. We are not liable for content posted by other users or for indirect losses, except in cases of wilful misconduct or gross negligence. Your statutory consumer rights still apply.</p>"""),
            ("End of service", """<p>You can stop using the app and delete your account at any time. If we decide to shut down the online service, we will give at least 30 days’ notice so you can save your artwork.</p>"""),
            ("Changes to these terms", """<p>We may update these terms. We will notify you in the app before any significant change takes effect. By continuing to use the app after that, you accept the updated terms.</p>"""),
            ("Governing law", f"""<p>Spanish law applies. If you are a consumer, you may bring a claim before the courts where you live. For questions or complaints, contact {email}.</p>"""),
        ],
    )

    english_doc(
        "/vandalz/normas/", "Community rules", "VANDALZ", icon="users",
        extra_top='<p class="note">The Hall of Fame will arrive in a future version. These rules will apply once publishing is available.</p>\n',
        intro="<p>The Hall of Fame is a place to show your style and respect other writers. These rules cover everything you publish, including artwork, usernames, and comments.</p>",
        sections=[
            ("What is prohibited", """<ul>
<li>Nudity, sexual content, or any content that sexualises minors.</li>
<li>Hate, insults, or harassment based on race, origin, religion, gender, sexual orientation, disability, or another characteristic.</li>
<li>Threats, graphic violence, or praise of terrorism.</li>
<li>Other people’s personal information (real names, phone numbers, addresses) or photos of people shared without permission.</li>
<li>Content that copies someone else’s work without permission or uses brands to mislead others.</li>
<li>Promoting crime, such as sharing specific places to paint without permission or selling drugs.</li>
<li>Spam, advertising, fraudulent links, or impersonating other writers.</li>
</ul>"""),
            ("Reporting content", f"""<p>Each piece, comment, and profile has a <strong>Report</strong> option. Choose a reason and add an explanation if you wish. You can also write to {email} with the username, the artwork or comment, and why you think it breaches the rules or the law.</p>
<p>We review reports as soon as possible. We immediately remove content that puts minors at risk and report it to the authorities.</p>"""),
            ("Blocking users", """<p>You can <strong>block</strong> a user from their profile to hide their artwork and comments. You can unblock them at any time.</p>"""),
            ("What happens when someone breaks the rules", """<ul>
<li>Remove the artwork or comment.</li>
<li>Warn the account holder.</li>
<li>Temporarily restrict publishing or commenting.</li>
<li>Close the account for serious or repeated violations.</li>
</ul>
<p>If we remove your content, we will explain why.</p>"""),
            ("Appealing a decision", f"""<p>If you think we made a mistake, contact {email} within six months and explain why. We will review the case and respond. You can also take your case to a certified out-of-court dispute settlement body or to the courts.</p>"""),
        ],
    )

    english_doc(
        "/vandalz/eliminar-cuenta/", "Delete your account and data", "VANDALZ", icon="trash",
        extra_top='<p class="note"><strong>VANDALZ currently has no accounts.</strong> Everything is stored only on your device. To delete it, go to <strong>Android Settings → Apps → VANDALZ → Storage → Clear data</strong> or uninstall the app. The steps below will apply when accounts become available.</p>\n',
        intro="<p>You can delete your <strong>VANDALZ</strong> account at any time, whether or not you have the app installed. VANDALZ is developed by kR4N30.</p>",
        sections=[
            ("In the app", """<ol>
<li>Open VANDALZ and sign in.</li>
<li>Go to <strong>Account</strong> → <strong>Delete account</strong>.</li>
<li>Confirm. Your account is deleted immediately.</li>
</ol>"""),
            ("Without the app", f"""<p>Email {email} from the address linked to your account, include your username, and use the subject <strong>“Delete VANDALZ account”</strong>. If you no longer have access to that email address, we will ask for another way to verify that the account is yours. We will delete it within 30 days and confirm when it is done.</p>"""),
            ("What gets deleted", """<ul>
<li>Your account and email address.</li>
<li>All your artwork in the online Black Book and the Hall of Fame, including layers, textures, and thumbnails.</li>
<li>Your likes and votes on comments.</li>
</ul>
<div class="note warn">Account deletion <strong>cannot be undone</strong>, and your online artwork will be lost. Sketches stored only on your phone stay there until you uninstall the app.</div>"""),
            ("What we keep", """<ul>
<li><strong>Comments:</strong> we keep them so conversations remain intact, with “deleted user” in place of your username.</li>
<li><strong>Username:</strong> we reserve it so nobody else can register it and impersonate you. We keep no other data with it.</li>
<li><strong>Backups:</strong> deleted automatically within 90 days.</li>
<li><strong>Moderation data:</strong> if your account was reported or sanctioned, we may keep the necessary records for up to one year to comply with the law.</li>
</ul>"""),
            ("Deleting some of your data", f"""<p>You can unpublish or delete artwork from your Black Book while keeping your account. For other data, contact {email}.</p>"""),
        ],
    )

    english_doc(
        "/aviso-legal/", "Legal notice", "kR4N30",
        intro="<p>Under Spanish Law 34/2002 on information society services and electronic commerce (LSSI), the owner of this website and the kR4N30 games is identified below.</p>",
        sections=[
            ("Owner", f"""<ul>
<li><strong>Owner:</strong> {owner}, a natural person</li>
<li><strong>Brand:</strong> kR4N30</li>
<li><strong>Country:</strong> Spain</li>
<li><strong>Email:</strong> {email}</li>
<li><strong>Website:</strong> https://kr4n30.github.io</li>
</ul>"""),
            ("Purpose", """<p>This website provides information about kR4N30 games, their legal terms, and how to get support. It is a personal project with no commercial activity. The games are free and have no advertising or purchases. If that changes, we will add the relevant tax details to this notice.</p>"""),
            ("Intellectual property", """<p>The text, logos (including the VANDALZ logo), and designs on this website belong to kR4N30 unless otherwise specified. Reproduction requires permission. The Inter font is used under the SIL Open Font License.</p>"""),
            ("Liability", """<p>We aim to keep the information accurate and up to date. We are not responsible for occasional errors or for content on linked external websites.</p>"""),
            ("Privacy and cookies", f"""<p>This website only uses analytics cookies <strong>if you accept them</strong> in the notice shown on your first visit. If you reject them, or until you choose, none are set. You can <a href="/aviso-legal/#s5" data-cookie-settings>change your choice</a> at any time from «Cookies» at the bottom of every page, or delete them in your browser.</p>
<div class="table-scroll"><table>
<tr><th>Cookie</th><th>Set by</th><th>Purpose</th><th>Duration</th></tr>
<tr><td><code>_ga</code></td><td>Google Analytics</td><td>Tell visitors apart without identifying them, to count visits</td><td>2 years</td></tr>
<tr><td><code>_ga_W7XNDQYQ3J</code></td><td>Google Analytics</td><td>Keep the state of the visit</td><td>2 years</td></tr>
</table></div>
<p>They tell us which pages are visited, from what kind of device and browser, and from which country or approximate city. We do not know who you are. We use Google Analytics through <strong>Firebase</strong> (Google Ireland Ltd. and Google LLC), which processes the data on our behalf and may do so outside the European Economic Area, for example in the United States, under the EU‑US Data Privacy Framework. Visit data is kept for up to 14 months. The legal basis is your consent (art. 22.2 LSSI and art. 6.1.a GDPR), which you can withdraw at any time. You can exercise your rights by writing to {email} and complain to the Spanish Data Protection Agency (<a href="https://www.aepd.es">AEPD</a>).</p>
<p>Your choice is stored in your browser (<code>kr4n30-cookies</code>, local storage) so we do not ask again. It is needed for the notice to work and is not used to track you. The website is hosted on GitHub Pages; GitHub may log your IP address for security purposes under its <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">privacy statement</a>.</p>
<p>Each game explains how it handles privacy in its own policy, such as the <a href="/vandalz/privacidad/">VANDALZ privacy policy</a>.</p>"""),
            ("Governing law", "<p>Spanish law applies.</p>"),
        ],
    )
