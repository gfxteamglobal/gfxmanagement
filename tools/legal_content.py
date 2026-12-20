# -*- coding: utf-8 -*-
"""Content of the six GFX Trading legal documents.

Edit the wording here, then run:  python3 tools/build_legal.py
Block types inside a section:
  ("p", "<html text>")   ("ul", ["item", ...])   ("ol", [...])   ("h3", "text")
  ("table", ["Head", ...], [["cell", ...], ...])   ("raw", "<html>")
"""

EMAIL = "gfxteamglobal@gmail.com"
VERSION = "1.0"
UPDATED = "20 December 2026"

# Flip to True ONLY after the administrator has approved every document and the
# profit split / timeframes have been reconciled with the website and client agreements.
# While False: pages show a "Draft" notice and are marked noindex.
APPROVED = False

DT = '<span class="draft-tag">Draft</span>'
TC = '<span class="draft-tag">To confirm</span>'

LINK = lambda slug, text: f'<a href="../{slug}/">{text}</a>'

# ---------------------------------------------------------------------------
DOCS = []

# 01 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="terms-and-conditions",
    nav="Terms & Conditions",
    title="Terms & Conditions",
    desc="The terms that apply to GFX Trading account management: profit sharing, investor access, trading risk, no refund policy, risk acknowledgment and client consent.",
    intro="These Terms &amp; Conditions set out the basis on which GFX Trading (&ldquo;GFX&rdquo;, &ldquo;we&rdquo;) provides account management services to clients (&ldquo;you&rdquo;, &ldquo;the client&rdquo;). Please read them, together with the other legal documents listed on this page, before account management begins.",
    callouts=[],
    sections=[
        dict(h="Profit Sharing", b=[
            ("p", "Net trading profits will be distributed according to the applicable account management agreement and agreed profit-sharing percentages."),
            ("p", f"The percentages and the way profit is calculated are explained in the {LINK('profit-sharing-policy','Profit Sharing Policy')}. Profit sharing applies to net trading profits, not to the original deposited capital."),
        ]),
        dict(h="Account Transparency", b=[
            ("p", "The client will receive an MT5 investor password to monitor account activity and trading performance."),
            ("p", "Investor access is intended for monitoring and does not provide trading permissions."),
        ]),
        dict(h="Trading Risk", b=[
            ("p", "Forex and gold trading involve significant financial risk."),
            ("p", f"Losses may occur, including the loss of the entire trading deposit. See the {LINK('risk-disclosure','Risk Disclosure')} for a fuller explanation."),
        ]),
        dict(h="No Refund Policy", b=[
            ("p", "Deposited trading capital will not be refunded by GFX if the trading account suffers losses or is blown."),
            ("p", "Capital cover is not offered on $50 flip accounts. If a flip account is wiped out, the deposit is not refunded."),
        ]),
        dict(h="Risk Acknowledgment", b=[
            ("p", "The client confirms that they understand the risks of trading and should only allocate money they can afford to lose."),
        ]),
        dict(h="No Guaranteed Returns", b=[
            ("p", "GFX does not guarantee profits or a specific rate of return."),
            ("p", "Past performance does not guarantee future results."),
        ]),
        dict(h="Client Consent", b=[
            ("p", "The client must review and accept the applicable terms before account management begins."),
            ("p", "How acceptance is recorded is set out in the applicable account management agreement."),
        ]),
        dict(h="Service Eligibility and Usage", b=[
            ("p", "The service is intended for people who are of legal age to enter a binding agreement where they live and who are permitted by the laws that apply to them to use it. You are responsible for checking that using the service is lawful in your country of residence."),
            ("ul", [
                "Account types and minimum deposits are those published on the GFX Trading website at the time you deposit: currently $50 per flip account, and a $400 minimum for long-term account management (shown on the website as &ldquo;normal management&rdquo;). " + TC,
                "GFX may decline, pause or stop offering the service to any person, for example where information is incomplete or the service cannot lawfully be provided.",
                "The service must not be used for any unlawful purpose, including money laundering or the transfer of funds that do not belong to you.",
            ]),
        ]),
        dict(h="Client Responsibilities", b=[
            ("p", "As a client you agree to:"),
            ("ul", [
                "give accurate and complete information, and keep it up to date;",
                "only deposit money you can afford to lose;",
                "keep your MT5 investor password, contact details and payment details secure, and not share access with others;",
                "check payment details carefully before sending any transfer, as transfers may not be reversible;",
                "follow the terms of your broker and of the MT5 platform;",
                "not interfere with, or attempt to instruct, trading on a managed account unless the account management agreement allows it;",
                "meet your own tax and reporting obligations; GFX does not provide tax advice.",
            ]),
        ]),
        dict(h="Account Management Conditions", b=[
            ("p", "While an account is under management:"),
            ("ul", [
                "GFX decides when, whether and how to trade, within the strategy and any limits stated in the account management agreement. GFX is not required to trade at any set frequency and may stay out of the market.",
                "The trading platform is MetaTrader 5 (MT5). Orders are executed by your broker under the broker's own terms.",
                f"Profit is settled in line with the {LINK('profit-sharing-policy','Profit Sharing Policy')}, and payments are made in line with the {LINK('withdrawal-payment-policy','Withdrawal &amp; Payment Policy')}.",
                "Results published on the GFX Trading website are historical records. They are not a forecast.",
            ]),
        ]),
        dict(h="Service Limitations", b=[
            ("ul", [
                "GFX does not guarantee uninterrupted service. Trading depends on market conditions, the broker, the MT5 platform and internet connections, which GFX does not control.",
                "Slippage, requotes, spread widening, platform outages and broker decisions can affect results.",
                "Nothing published by GFX is financial, investment, legal or tax advice.",
                "To the extent permitted by applicable law, GFX is not responsible for losses that result from market movements, broker or platform failures, or other events outside its reasonable control.",
            ]),
        ]),
        dict(h="Termination", b=[
            ("p", "A client may ask to end account management at any time by contacting GFX in writing. Notice periods, if any, are set out in the account management agreement."),
            ("p", "GFX may suspend or end the service if, for example, the client gives false information, breaks these terms, misuses account access, or if continuing would be unlawful or impractical."),
            ("ul", [
                "Open positions, final settlement of any net trading profit and payment of any amount due are handled under the Profit Sharing Policy and the Withdrawal &amp; Payment Policy.",
                "Ending the service does not make deposited capital refundable. Sections 03 to 06 continue to apply after the service ends.",
            ]),
        ]),
        dict(h="Dispute Resolution", b=[
            ("p", f"If you have a concern, please contact GFX in writing at <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with the account number and a description of the issue. GFX will review it and reply in good faith."),
            ("p", "MT5 account records and broker statements will normally be the main reference for any question about trading activity or balances."),
            ("p", "If a dispute cannot be resolved by discussion, it will be handled as set out in the applicable account management agreement, including the governing law and the place where disputes are decided. " + TC),
        ]),
        dict(h="Changes to These Terms", b=[
            ("p", "GFX may update these terms. The version number and last-updated date at the top of this page show the current version. Changes do not apply to an account management agreement already accepted unless the client agrees to them."),
        ]),
    ],
    bottom_note="These Terms &amp; Conditions are based on the GFX Trading terms shown to clients. They are not financial, investment, legal or tax advice. They do not state or imply that GFX Trading holds any regulatory licence or authorisation.",
))

# 02 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="privacy-policy",
    nav="Privacy Policy",
    title="Privacy Policy",
    desc="How GFX Trading collects, uses, stores, shares and retains client information, and the privacy choices available to clients.",
    intro="This Privacy Policy explains what personal information GFX Trading collects from clients, why it is collected, how it is looked after, and what choices you have. It applies to the GFX Trading website and to account management services.",
    callouts=[],
    sections=[
        dict(h="Personal Information Collected", b=[
            ("p", "Depending on the service you use, we may collect:"),
            ("ul", [
                "<strong>Contact details:</strong> your name, email address, phone or WhatsApp number, and messaging handles (for example Telegram or Instagram) when you contact us;",
                "<strong>Account details:</strong> your MT5 account number and the broker account information needed to manage and monitor the account;",
                "<strong>Verification information:</strong> information we reasonably need to verify who you are, for example before approving a withdrawal;",
                "<strong>Payment details:</strong> the bank or cryptocurrency wallet details you give us so that we can make payments to you, and records of deposits and withdrawals;",
                "<strong>Communications:</strong> messages and documents you send us;",
                "<strong>Website data:</strong> basic technical and usage information collected by the website and its analytics tools (see section 07).",
            ]),
        ]),
        dict(h="How Client Information Is Used", b=[
            ("ul", [
                "to set up, manage and monitor accounts and to provide the MT5 investor access;",
                "to confirm deposits and to verify and process withdrawals;",
                "to calculate and settle profit shares;",
                "to answer questions and provide support;",
                "to keep records, prevent fraud, and meet legal obligations;",
                "to understand how the website is used and to improve it.",
            ]),
        ]),
        dict(h="Data Storage and Protection", b=[
            ("p", "We keep client information in the tools we use to run the service, which may include email, messaging applications, spreadsheets and the trading platform. We take reasonable steps to protect it, such as limiting access to the people who need it and using account protections offered by those tools."),
            ("p", "No system is completely secure, and we cannot guarantee absolute security. GFX Trading does not claim any formal security certification or audit for its systems."),
        ]),
        dict(h="Information Sharing", b=[
            ("p", "We share information only where it is needed to provide the service or where the law requires it. This may include:"),
            ("ul", [
                "your broker and the trading platform, to open, operate and monitor the account;",
                "banks, cryptocurrency networks and payment intermediaries, to send or receive payments;",
                "professional advisers, or public authorities, where we are legally required to or need to protect our legal rights.",
            ]),
            ("p", "We do not publish clients' names or broker identifiers. Results on the website are shown anonymously, with clients and accounts identified by number only."),
            ("p", "GFX Trading does not sell client personal information. " + TC),
        ]),
        dict(h="Data Retention", b=[
            ("p", "We keep personal information for as long as it is needed to provide the service, to keep financial and account records, to resolve disputes and to meet legal requirements. When it is no longer needed, we aim to delete it or make it anonymous."),
            ("p", "A fixed retention period is not stated here. " + TC),
        ]),
        dict(h="Client Privacy Rights", b=[
            ("p", "Subject to the laws that apply to you and to records we must keep, you may ask us to:"),
            ("ul", [
                "tell you what personal information we hold about you;",
                "correct information that is wrong or out of date;",
                "delete information we no longer need to keep;",
                "stop using your information for a purpose you object to, or withdraw consent you have given.",
            ]),
            ("p", f"To make a request, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. We may need to verify your identity first, and we will tell you if we cannot fully meet a request and why."),
        ]),
        dict(h="Website Analytics and Third Parties", b=[
            ("ul", [
                "The website uses Google tag / Google Tag Manager to measure how the site is used. Google may receive technical information such as your IP address and browser details.",
                "The website loads fonts from Google Fonts, which means your browser contacts Google servers when a page loads.",
                "The website contains a partner link to the broker JustMarkets. If you follow it, JustMarkets collects information under its own privacy policy, not this one.",
                "Links to Instagram, Telegram, Discord and WhatsApp lead to services run by other companies with their own privacy practices.",
            ]),
        ]),
        dict(h="Changes and Contact", b=[
            ("p", f"We may update this policy. The version number and last-updated date at the top of the page show the current version. Questions about privacy can be sent to <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
        ]),
    ],
    bottom_note="This Privacy Policy describes current practice in plain terms. It does not claim any privacy certification or compliance status, and it does not replace any rights you have under the law that applies to you.",
))

# 03 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="risk-disclosure",
    nav="Risk Disclosure",
    title="Risk Disclosure",
    desc="Plain-language risk warning for GFX Trading clients: forex and CFD risks, leverage, gold volatility, possible total loss of capital and no guaranteed returns.",
    intro="Trading carries a high level of risk. This document explains the main risks in plain language. Read it carefully before you deposit any money, and ask us if anything is unclear.",
    callouts=[("risk", "Risk warning", [
        "<strong>You can lose some or all of the money you deposit.</strong> Forex, CFD and gold trading are leveraged and volatile. Only use money you can afford to lose.",
        "<strong>Nothing is guaranteed.</strong> GFX does not guarantee any profit or rate of return, and past performance does not guarantee future results.",
        "<strong>Capital is not protected.</strong> Deposited capital is not refunded if the account suffers losses or is blown. Capital cover is not offered on $50 flip accounts.",
    ])],
    sections=[
        dict(h="Forex and CFD Trading Risks", b=[
            ("p", "Forex and contracts for difference (CFDs) are leveraged products. You do not own the underlying asset; the result depends on price movements, and those can be fast and hard to predict."),
            ("ul", [
                "<strong>Execution risk:</strong> orders may be filled at a worse price than expected (slippage) or rejected, especially around news.",
                "<strong>Spread and cost risk:</strong> spreads, commissions and swaps can widen or change, and they reduce results.",
                "<strong>Gap risk:</strong> prices can jump past a stop-loss level, for example over a weekend or after an announcement.",
                "<strong>Platform and broker risk:</strong> outages, connection problems or broker decisions can affect an account. The broker is a separate company that GFX does not control.",
            ]),
        ]),
        dict(h="Leverage and Market Volatility", b=[
            ("p", "Leverage lets a small amount of capital control a much larger position. It increases potential gains, and it increases potential losses by the same amount."),
            ("ul", [
                "A small move against a leveraged position can lead to a large loss, a margin call or an automatic stop-out.",
                "Markets can become highly volatile with little warning, for example around economic data, central bank decisions or geopolitical events.",
                "Losses can happen quickly. Even careful risk management cannot remove this risk.",
            ]),
        ]),
        dict(h="Possibility of Partial or Total Capital Loss", b=[
            ("p", "An account may lose part of its value or all of it. A total loss is a real possibility, not a remote one."),
            ("ul", [
                "Some accounts shown in GFX Trading's published results closed with a full loss. The website labels these accounts as &ldquo;Blown&rdquo;.",
                "Under the Terms &amp; Conditions, deposited trading capital is not refunded if the account suffers losses or is blown.",
                "Small deposits such as $50 flip accounts can show very large percentage swings, both up and down.",
            ]),
        ]),
        dict(h="Risks Associated with Gold Trading", b=[
            ("p", "Gold (XAUUSD) is one of the most volatile instruments traded. Price can move sharply within minutes."),
            ("ul", [
                "Gold is sensitive to interest rates, the US dollar, inflation data, central bank news and geopolitical events.",
                "Spreads can widen sharply during news, and prices can gap.",
                "Short-term approaches such as breakout trading and scalping place many trades and are more exposed to spreads, slippage and execution speed, and they require strict discipline.",
            ]),
        ]),
        dict(h="Past Performance Does Not Guarantee Future Results", b=[
            ("p", "The results published on the GFX Trading website are a record of what happened in the past on specific accounts, over short periods. They are not a promise or a forecast."),
            ("ul", [
                "A strong result on one account does not mean the next account will do the same.",
                "Figures such as win rate, profit factor and return on deposit describe past data only.",
                "Percentages can look large when the starting balance is small.",
            ]),
        ]),
        dict(h="No Guaranteed Returns", b=[
            ("p", "GFX does not guarantee profits, a minimum return or any specific rate of return. Any example or illustration on this website or in a conversation is not a forecast and not a guarantee."),
        ]),
        dict(h="Client Responsibility for Understanding Investment Risks", b=[
            ("ul", [
                "You are responsible for deciding whether this service is suitable for you and for understanding the risks before you deposit.",
                "Only use money you can afford to lose. Do not borrow to fund an account.",
                "Use your MT5 investor access to follow your account, and ask GFX if something is unclear.",
                "Consider getting independent financial, legal and tax advice. GFX does not provide it.",
            ]),
        ]),
    ],
    bottom_note="This Risk Disclosure cannot list every risk of trading. It is not financial, investment, legal or tax advice, and it does not state or imply that GFX Trading holds any regulatory licence or authorisation.",
))

# 04 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="investor-agreement",
    nav="Investor Agreement",
    title="Investor Agreement",
    desc="The relationship between GFX Trading and investors: scope of account management, responsibilities, account ownership and access, MT5 investor password, profit distribution, losses and termination.",
    intro="This Investor Agreement describes how GFX Trading and an investor work together when GFX manages a trading account. It sets out who does what, who owns what, and what happens with profits, losses and the end of the arrangement.",
    callouts=[("draft", "Draft: pending administrator approval", [
        "Profit percentages are not repeated here; they are set out in the Profit Sharing Policy, which is still awaiting administrator approval. Items marked &ldquo;To confirm&rdquo; must be confirmed against the signed client agreement before this page is published.",
        "If this document and the signed account management agreement differ, the signed agreement should prevail. Administrator to confirm.",
    ])],
    sections=[
        dict(h="Relationship Between GFX Trading and Investors", b=[
            ("p", "GFX Trading provides account management services to the investor. GFX trades the account; the investor funds it and receives a share of net trading profit as set out in the Profit Sharing Policy."),
            ("p", "This document does not create a partnership, joint venture or employment relationship. It does not state or imply that GFX Trading holds any regulatory licence or authorisation."),
        ]),
        dict(h="Scope of Account Management Services", b=[
            ("p", "The service covers:"),
            ("ul", [
                "placing, managing and closing trades on the MetaTrader 5 (MT5) account, using GFX's own trading approach and judgement;",
                "giving the investor view-only MT5 access to follow the account;",
                "calculating and settling profit shares;",
                "processing approved withdrawals under the Withdrawal &amp; Payment Policy.",
            ]),
            ("p", "The service does not include financial, investment, legal or tax advice, and it does not include any guarantee of profit or protection of capital."),
        ]),
        dict(h="Responsibilities of GFX Trading", b=[
            ("ul", [
                "manage the account with reasonable care and in line with the strategy and any limits agreed;",
                "provide MT5 investor access and keep the investor informed of the account's status;",
                "calculate profit shares accurately and show how they were calculated;",
                "handle investor information as described in the Privacy Policy;",
                "answer questions and concerns in good faith.",
            ]),
            ("p", "GFX Trading does not control the broker, the platform or the market, and it does not guarantee any result."),
        ]),
        dict(h="Responsibilities of the Investor", b=[
            ("ul", [
                "give accurate information and keep it up to date;",
                "deposit only money the investor can afford to lose;",
                "keep investor access credentials confidential;",
                "not place, change or close trades on a managed account, or try to give GFX trading instructions, unless the account management agreement allows it;",
                "check payment details before sending funds;",
                "read and accept the Terms &amp; Conditions, the Risk Disclosure and this agreement before account management begins;",
                "meet the investor's own tax and legal obligations.",
            ]),
        ]),
        dict(h="Account Ownership and Access", b=[
            ("h3", "Account ownership"),
            ("p", "Ownership concerns who holds the trading account and who is entitled to the money in it. This is determined by the applicable account management agreement and the broker's account terms. " + TC),
            ("h3", "Account management"),
            ("p", "Management is the service GFX provides: deciding and placing trades. Managing an account does not by itself transfer ownership of the account or of the funds in it, and ownership of an account does not by itself give the owner the right to trade it while it is under management."),
            ("h3", "Access"),
            ("p", "Trading access is held by GFX for the purpose of managing the account. The investor receives view-only access (see section 06)."),
        ]),
        dict(h="MT5 Investor Password and Monitoring", b=[
            ("p", "The investor receives an MT5 investor password to monitor account activity and trading performance."),
            ("ul", [
                "Investor access is for monitoring only. It does not provide trading permissions.",
                "The investor should keep the password confidential and tell GFX straight away if it may have been shared or lost.",
                "MT5 records are the main reference for balances, trades and results.",
            ]),
        ]),
        dict(h="Profit Distribution", b=[
            ("p", f"Net trading profit is shared between GFX and the investor according to the percentages and method set out in the {LINK('profit-sharing-policy','Profit Sharing Policy')}. Profit sharing applies to net trading profits, not to the original deposited capital."),
            ("p", f"Payments of the investor's share, and withdrawals generally, follow the {LINK('withdrawal-payment-policy','Withdrawal &amp; Payment Policy')}."),
        ]),
        dict(h="Treatment of Trading Losses", b=[
            ("ul", [
                "Trading losses reduce the account balance and are borne by the investor's deposited capital.",
                "GFX does not refund or compensate deposited capital lost to trading, including where an account is blown. Capital cover is not offered on $50 flip accounts.",
                "No profit is shared in any period in which the account has no net trading profit.",
                "Whether GFX shares in losses in any way is only as stated in the signed account management agreement. " + TC,
            ]),
        ]),
        dict(h="Termination Conditions", b=[
            ("ul", [
                "The investor may ask to end the arrangement by written notice to GFX. Any notice period is stated in the account management agreement.",
                "GFX may suspend or end the arrangement for breach, false information, misuse of access, or where continuing would be unlawful or impractical.",
                "On termination, open positions are handled as the account management agreement provides; net trading profit is settled under the Profit Sharing Policy; and amounts due are paid under the Withdrawal &amp; Payment Policy.",
                "Termination does not make deposited capital refundable.",
            ]),
        ]),
    ],
    bottom_note="This Investor Agreement summarises how GFX Trading and an investor work together. It is not financial, investment, legal or tax advice. The signed account management agreement and the Terms &amp; Conditions also apply.",
))

# 05 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="profit-sharing-policy",
    nav="Profit Sharing Policy",
    title="Profit Sharing Policy",
    desc="How GFX Trading shares net trading profit with investors: flip account and long-term account management percentages, calculation method, losses, conditions, settlement and numerical examples.",
    intro="This policy explains how profit is calculated and shared between GFX Trading and an investor, for each of the two account management arrangements. Profit sharing applies to net trading profits only, never to the original deposited capital.",
    callouts=[("draft", "Draft: percentages pending administrator approval", [
        "The percentages in this policy (Flip account: GFX 60% / Investor 40%; Long-term account management: GFX 50% / Investor 50%) <strong>differ from the 50 / 50 split currently shown in the Plan section of the website</strong>, which applies the same split to both plans.",
        "This must be reconciled, and the website, this policy and the signed client agreements made consistent, before this page is published.",
    ])],
    sections=[
        dict(h="Profit Calculation Methodology", b=[
            ("p", "Profit is calculated for each account from MT5 account records:"),
            ("ol", [
                "Start with the account's <strong>current or closing balance</strong>.",
                "Add any <strong>withdrawals</strong> already taken from the account.",
                "Subtract the <strong>total deposited capital</strong> (the starting deposit plus any later deposits).",
                "The result is the <strong>net trading profit</strong>. If it is zero or negative, there is no profit to share.",
                "The agreed percentages are then applied to the net trading profit.",
            ]),
            ("p", "Spreads, commissions and swaps are already reflected in the MT5 balance. Because the original deposit is subtracted first, profit sharing never applies to the deposited capital itself. " + DT),
        ]),
        dict(h="Definition of Net Trading Profit", b=[
            ("p", "<strong>Net trading profit</strong> means the amount by which an account's balance, plus any withdrawals already taken, exceeds the total capital deposited into it. It is measured after trading losses, spreads, commissions and swaps."),
            ("ul", [
                "It does not include the deposited capital.",
                "Floating (unrealised) results on open positions are not treated as distributable profit until they are realised, unless the account management agreement says otherwise. " + DT,
                "Where an account is restarted after profits were withdrawn, the restart deposit is the starting capital of the new round. " + DT,
            ]),
        ]),
        dict(h="Applicable Profit-Sharing Percentages", b=[
            ("raw", '<div class="split"><div><h3>Flip account</h3><div class="big">60% / 40%</div><p>GFX Trading 60%<br>Investor 40%</p></div><div><h3>Long-term account management</h3><div class="big">50% / 50%</div><p>GFX Trading 50%<br>Investor 50%</p></div></div>'),
            ("p", "These percentages are applied to net trading profit only. " + DT),
            ("ul", [
                "<strong>Flip account:</strong> a small-deposit account run through the flip strategy. The website currently shows a $50 deposit per account.",
                "<strong>Long-term account management:</strong> an account managed over a longer period. The website currently shows a $400 minimum deposit and calls this &ldquo;normal management&rdquo;. " + TC,
            ]),
        ]),
        dict(h="Conditions for Profit Distribution", b=[
            ("p", "A profit share is distributed only when:"),
            ("ul", [
                "the account has a net trading profit as defined in this policy, and that profit has been realised in the account balance;",
                "the account is in good standing and there is no unresolved dispute about it;",
                "the investor's identity and payment details have been verified under the Withdrawal &amp; Payment Policy;",
                "the amount has been calculated and shown to the investor, and the settlement point set out in the account management agreement has been reached.",
            ]),
            ("p", "Meeting these conditions does not guarantee that any profit will exist."),
        ]),
        dict(h="Treatment of Trading Losses", b=[
            ("ul", [
                "Trading losses reduce the account balance. No profit is shared when there is no net trading profit.",
                "Because profit is measured against total deposited capital, earlier losses must be recovered before any profit is shared. For example, if an account falls below its deposit and later rises again, profit sharing starts only once the balance (plus withdrawals) is above the deposited capital.",
                "GFX does not refund or compensate deposited capital lost to trading, including when an account is blown. Capital cover is not offered on $50 flip accounts.",
                "GFX does not charge the investor for losses beyond the funds deposited in the account. " + TC,
            ]),
        ]),
        dict(h="Account Management Conditions", b=[
            ("ul", [
                "Trading is carried out on MetaTrader 5 (MT5) by GFX. The investor has view-only MT5 access.",
                "The arrangement that applies (Flip account or Long-term account management) is stated in the account management agreement.",
                "Deposits are recognised as trading capital only after they have been verified.",
                "Trading is at the investor's risk. No profit or return is guaranteed.",
            ]),
        ]),
        dict(h="Settlement and Calculation Procedures", b=[
            ("ol", [
                "<strong>Settlement point.</strong> Profit is settled when the account is closed, when profits are withdrawn, or at another point stated in the account management agreement.",
                "<strong>Calculation.</strong> GFX calculates net trading profit from the MT5 records using the method above.",
                "<strong>Statement.</strong> GFX shows the investor the calculation, including the balance, deposits, withdrawals, net trading profit and each side's share.",
                "<strong>Checking.</strong> The investor can compare the figures against MT5 using the investor password and raise any difference in writing.",
                "<strong>Payment.</strong> The investor's share is paid under the Withdrawal &amp; Payment Policy. GFX's share is retained or deducted as agreed.",
            ]),
            ("p", "The time allowed to raise a difference is set out in the account management agreement. " + TC),
        ]),
        dict(h="Worked Examples", b=[
            ("p", "These examples are illustrations only. They are not a forecast and not a guarantee of profit."),
            ("raw", '<div class="tbl"><table><thead><tr><th>Arrangement</th><th>Net profit</th><th>GFX Trading</th><th>Investor</th></tr></thead><tbody>'
                    '<tr><td>Flip account</td><td>$1,000</td><td><b>$600</b></td><td><b>$400</b></td></tr>'
                    '<tr><td>Long-term account management</td><td>$1,000</td><td><b>$500</b></td><td><b>$500</b></td></tr>'
                    '</tbody></table></div>'),
            ("raw", '<div class="ex"><h3>Example A: flip account, profit is measured against the deposit</h3><ul>'
                    '<li>Deposit: $50. Closing balance: $550. No withdrawals.</li>'
                    '<li>Net trading profit = $550 + $0 &minus; $50 = <strong>$500</strong> (the $50 deposit is not shared).</li>'
                    '<li>GFX Trading 60% = $300. Investor 40% = $200.</li></ul></div>'),
            ("raw", '<div class="ex"><h3>Example B: long-term account management</h3><ul>'
                    '<li>Deposit: $1,000. Closing balance: $1,400. No withdrawals.</li>'
                    '<li>Net trading profit = $1,400 &minus; $1,000 = <strong>$400</strong>.</li>'
                    '<li>GFX Trading 50% = $200. Investor 50% = $200.</li></ul></div>'),
            ("raw", '<div class="ex"><h3>Example C: a loss</h3><ul>'
                    '<li>Deposit: $1,000. Closing balance: $800.</li>'
                    '<li>Net trading result = $800 &minus; $1,000 = <strong>&minus;$200</strong>. There is no net trading profit, so nothing is shared.</li>'
                    '<li>The $200 loss is not refunded.</li></ul></div>'),
        ]),
    ],
    bottom_note="This Profit Sharing Policy must match the signed account management agreement. It is not financial, investment, legal or tax advice, and no profit or return is guaranteed.",
))

# 06 ------------------------------------------------------------------------
DOCS.append(dict(
    slug="withdrawal-payment-policy",
    nav="Withdrawal & Payment Policy",
    title="Withdrawal & Payment Policy",
    desc="How deposits and withdrawals work at GFX Trading: accepted payment methods, deposit confirmation, withdrawal steps, indicative processing times, fees, payment verification and eligibility.",
    intro="This policy explains how money moves in and out of your GFX Trading account: how deposits are confirmed, how withdrawals are requested and approved, and what can affect timing and cost.",
    callouts=[("draft", "Draft: processing timeframes pending administrator approval", [
        "The withdrawal processing timeframes in section 04 are proposed draft terms. They are indicative estimates, not an established GFX guarantee, and must be approved by the administrator before this page is published.",
    ])],
    sections=[
        dict(h="Accepted Payment Methods", b=[
            ("p", "GFX Trading accepts the following payment methods:"),
            ("ul", [
                "<strong>Cryptocurrency transfers:</strong> funds are sent to, or received from, a cryptocurrency wallet.",
                "<strong>Bank transfers:</strong> funds are sent to, or received from, a bank account.",
            ]),
            ("p", "The specific cryptocurrencies, networks, wallet addresses and bank account details are provided directly to you in writing by GFX when you are ready to deposit. They are not listed on this page, and you should not send funds to any details that did not come from GFX through its official contact channels."),
        ]),
        dict(h="Deposit Confirmation", b=[
            ("p", "Deposits must be verified before they are recognised as available trading capital."),
            ("ul", [
                "GFX checks that the payment has been received and that it matches the investor's details.",
                "Until a deposit is confirmed, it is not treated as trading capital and the account is not funded with it.",
                "Cryptocurrency and bank payments can take time to arrive, and an amount received may differ from the amount sent because of fees (see section 05).",
            ]),
        ]),
        dict(h="Withdrawal Procedures", b=[
            ("ol", [
                "<strong>Request.</strong> The investor submits a withdrawal request to GFX in writing.",
                "<strong>Verification.</strong> GFX verifies the investor and the relevant account information.",
                "<strong>Checks.</strong> Account performance and the applicable profit-sharing calculations are checked.",
                "<strong>Payment.</strong> Approved withdrawal amounts are processed using an agreed payment method.",
                "<strong>Confirmation.</strong> Confirmation is provided once processing is completed.",
            ]),
        ]),
        dict(h="Withdrawal Processing Timeframes", b=[
            ("p", "These are proposed indicative targets. " + DT),
            ("raw", '<div class="tbl"><table><thead><tr><th>Method</th><th>Indicative target after approval</th></tr></thead><tbody>'
                    '<tr><td>Cryptocurrency withdrawals</td><td><b>approximately 24&ndash;48 business hours</b></td></tr>'
                    '<tr><td>Bank transfer withdrawals</td><td><b>approximately 3&ndash;5 business days</b></td></tr>'
                    '</tbody></table></div>'),
            ("ul", [
                "<strong>Internal processing</strong> is the time GFX takes to prepare and send an approved payment. The targets above run from the moment a withdrawal is approved.",
                "<strong>Settlement</strong> is the time banks, blockchain networks and payment intermediaries then take to deliver the money. GFX does not control it.",
            ]),
            ("p", "These timeframes are indicative estimates, not guaranteed completion times, and they are not an established GFX guarantee. Actual settlement can be affected by external banking institutions, blockchain congestion, weekends, public holidays, verification requirements and payment-provider delays."),
        ]),
        dict(h="Transaction Fees", b=[
            ("p", "Applicable network, banking and intermediary fees may be deducted from, or charged on top of, a payment where relevant. These fees are set by the networks, banks and providers involved and can change."),
            ("p", "This policy does not state exact fees. GFX will tell you about any fee that applies to your payment before it is sent, where it is known."),
        ]),
        dict(h="Payment Verification", b=[
            ("p", "To help prevent incorrect or unauthorised payments, GFX may:"),
            ("ul", [
                "verify the identity of the person asking for a withdrawal;",
                "confirm that the receiving bank account or wallet belongs to the investor;",
                "confirm changed payment details through a second channel before using them;",
                "pause or decline a payment where information is missing, inconsistent or suspicious.",
            ]),
            ("p", "Investors are responsible for giving correct payment details. Cryptocurrency transfers cannot normally be reversed, and a payment sent to wrong details may not be recoverable."),
        ]),
        dict(h="Withdrawal Eligibility", b=[
            ("p", "Withdrawals are subject to:"),
            ("ul", [
                "account status;",
                "available account balance;",
                "applicable profit-sharing calculations;",
                "verification;",
                "any previously agreed account management conditions.",
            ]),
            ("h3", "Withdrawing profits"),
            ("p", "Available profits are the investor's share of net trading profit that has been realised and calculated under the Profit Sharing Policy."),
            ("h3", "Withdrawing trading capital"),
            ("p", "Trading capital is the money deposited into the account. A request to withdraw capital is handled under the account management agreement and may affect, or end, account management. Deposited capital is at risk: it is not protected or guaranteed, and it is not refunded if the account suffers losses or is blown."),
        ]),
    ],
    bottom_note="Timeframes on this page are indicative and, until approved, draft. This policy does not state or imply that GFX Trading holds any payment-institution or other regulatory authorisation.",
))
