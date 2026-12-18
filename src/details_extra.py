# Extra content for the most important service pages.
# Merged into details.D by build.py: "need" and "more" are new sections, "faqs" are appended.
# Rules: no invented prices, numbers, guarantees or client results. Facts must be checkable.

X = {
    "irs-tax-filing": {
        "need": [
            "Your LLC's formation documents and EIN letter",
            "The owner's full name, address, country of residence and foreign tax ID number, if you have one",
            "Bank and payment statements for the tax year (US bank, Payoneer, Wise, Stripe, Amazon or Shopify payouts)",
            "A list of money you put into the LLC or took out of it during the year, and who paid the formation costs",
            "Copies of any earlier IRS filings or IRS letters for the company",
        ],
        "more": [
            ("Who has to file Form 5472", "The IRS calls a US LLC that is wholly owned by one foreign person a foreign-owned U.S. disregarded entity. Its instructions say such an LLC must file a pro forma Form 1120 with Form 5472 attached for any year it has a reportable transaction with a related party, such as its owner. Most single-member LLCs owned by sellers in Pakistan, the UK or the UAE fall in this group."),
            ("Reportable transactions are wider than most owners think", "For a foreign-owned single-member LLC, the IRS counts amounts paid or received in connection with forming, dissolving, acquiring or disposing of the company, including contributions to it and distributions from it. Paying the formation fee yourself or moving money between you and the LLC can be enough, even in a year with no sales."),
            ("Paper only, sent to a special address", "The Form 5472 instructions say a foreign-owned U.S. disregarded entity cannot file Form 5472 electronically. The return is faxed or mailed to a special IRS unit in Ogden, Utah, with 'Foreign-owned U.S. DE' written across the top of the Form 1120, not to the normal Form 1120 addresses."),
            ("Deadline and extension", "Form 5472 is due with the pro forma Form 1120, by that return's due date. For an LLC that uses the calendar year this is normally April 15. An extension can be requested on Form 7004, which must be faxed or mailed by the regular due date."),
            ("The penalty is serious", "The IRS can assess a $25,000 penalty for not filing Form 5472 on time and in the right way, and a substantially incomplete form counts as not filing. If the failure continues more than 90 days after an IRS notice, a further $25,000 can apply for each 30-day period, and the IRS says there is no maximum."),
        ],
        "faqs": [
            ("My LLC had no sales this year. Do I still need to file Form 5472?", "Often yes. The trigger is a reportable transaction with a related party, not profit. Paying formation costs or putting money into the LLC can count, so most new foreign-owned LLCs need to file in their first year."),
            ("Can Form 5472 be filed online?", "Not for a foreign-owned single-member LLC. The IRS instructions say it must be faxed or mailed to a special address, so make sure whoever files for you keeps the fax confirmation or mailing proof."),
            ("Is Form 5472 the same as paying US income tax?", "No. Form 5472 is an information return. Whether you owe US income tax is a separate question that depends on your activities and your country's tax treaty. We tell you what applies and when you should speak to a tax adviser in your country as well."),
            ("I missed Form 5472 for past years. What now?", "Do not ignore it. We review which years are missing, prepare the late returns and explain the options. The IRS decides on any penalty, so we cannot promise it will be removed."),
        ],
    },
    "account-reinstatement": {
        "need": [
            "The exact deactivation or suspension notice from Seller Central (screenshot or copied text)",
            "Access to your Account Health page, or screenshots of it",
            "Any appeals you have already sent and Amazon's replies",
            "Supplier invoices and receipts for the affected products",
            "A short note in your own words about what happened",
        ],
        "more": [
            ("Why most appeals get rejected", "The usual reasons are an appeal that answers the wrong problem, a plan of action that blames Amazon or the customer, missing or unclear invoices, and sending the same appeal again and again. We fix the cause first and only then write the appeal."),
            ("What a strong plan of action looks like", "It has three short parts: the real root cause, what you have already corrected, and what you will do so it never happens again. It is specific to your account, backed by documents, and free of copy-paste templates."),
            ("Do not open a new account", "Opening another seller account while your main account is deactivated usually breaks Amazon's rules on multiple accounts and can get both accounts blocked. Focus on reinstating the original account."),
        ],
        "faqs": [
            ("My appeal was already rejected. Can you still help?", "Yes. We review what was sent, find what Amazon did not accept, and prepare a corrected appeal with the right evidence. A rushed second appeal often does more harm, so we check everything first."),
            ("Do you need my Seller Central login?", "Not always. We can work from screenshots and documents you send. If you prefer, you can give our team user access through Seller Central's user permissions instead of sharing your password."),
            ("How long does reinstatement take?", "It depends on the reason and how quickly Amazon reviews the appeal. Simple performance cases can move quickly; Section 3, authenticity and related-account cases usually take longer and may need more than one round."),
        ],
    },
    "section-3": {
        "need": [
            "The full Section 3 notice and any follow-up emails from Amazon",
            "Account Health screenshots and the list of affected ASINs",
            "Supplier invoices, licences or letters of authorisation for those products",
            "Details of any other accounts or businesses linked to you",
        ],
        "more": [
            ("What Section 3 means", "Section 3 of Amazon's Business Solutions Agreement lets Amazon suspend or end selling privileges when it believes there is a serious risk to customers, to Amazon or to other sellers. These cases are reviewed more strictly than normal performance suspensions."),
            ("Why these cases need extra care", "Section 3 notices are often short and do not explain everything. The appeal has to address the concern Amazon actually has, with solid evidence, so we spend time on investigation before anything is written."),
        ],
        "faqs": [
            ("Can a Section 3 deactivation be reversed?", "Some can, some cannot. It depends on the reason and the evidence you can show. We tell you honestly after reviewing your case, before you pay for a full appeal."),
            ("Should I contact Amazon support or sellers on forums first?", "Avoid sending emotional or incomplete messages to Amazon while the case is open. Every message is part of your case history, so it is better to send one complete, well-prepared appeal."),
        ],
    },
    "brand-approval": {
        "need": [
            "The brand names or ASINs you want to sell",
            "Your supplier details (authorised distributor or the brand itself)",
            "Real invoices for stock you have actually bought, with your business name and address",
            "Your seller account's marketplace (Amazon.com, Amazon.co.uk and so on)",
        ],
        "more": [
            ("Category, brand and ASIN approvals are different", "Some restrictions apply to a whole category, some to one brand, and some to a single product. Amazon shows what is required when you try to list the item, and the right documents depend on which one it is."),
            ("Never use edited or fake invoices", "Invoices must be real, unaltered and for stock you actually purchased. Altered documents are one of the fastest ways to lose a seller account, so we only work with genuine paperwork."),
            ("Approval is not permission from the brand", "Being ungated by Amazon does not stop a brand owner from complaining if they do not allow resellers. We check this risk before you buy stock, so your money goes into brands you can keep selling."),
        ],
        "faqs": [
            ("Can you guarantee approval?", "No. Amazon makes the final decision based on your account and documents. We prepare the application properly and pick brands and suppliers that give you a realistic chance."),
            ("Do you provide invoices?", "No. We never create or sell invoices. We help you find legitimate suppliers and make sure your own invoices meet Amazon's requirements."),
        ],
    },
    "us-llc": {
        "need": [
            "A clear copy of your passport",
            "Your home address (and proof of address for banking later)",
            "Two or three name choices for your LLC",
            "Which state you prefer, or let us recommend one",
            "Email and phone number for official notices",
        ],
        "more": [
            ("You do not need to live in the USA", "Non-US residents can own a US LLC. You need a registered agent with an address in the state, which we arrange as part of the service."),
            ("Getting an EIN without an SSN", "Non-US owners apply for an EIN with IRS Form SS-4. The online application is only for applicants in the US, so international applicants apply by phone, fax or mail. We prepare and submit it for you."),
            ("The yearly filing most owners miss", "A foreign-owned single-member LLC generally has to file Form 5472 with a pro forma Form 1120 every year, even with no income. Missing it can lead to a $25,000 penalty, so we remind you and can file it for you."),
        ],
        "faqs": [
            ("Do I need a US LLC to sell on Amazon.com?", "Not always, but many sellers outside the US form one to make banking, payment platforms and supplier accounts easier. We explain whether it makes sense for your situation before you spend money."),
            ("Can you open a US bank account too?", "Yes. We help you apply for a business account that accepts non-resident owners. Approval is the bank's decision, and matching names and addresses on every document makes a big difference."),
        ],
    },
    "uk-ltd": {
        "need": [
            "Passport copy for every director and shareholder",
            "Home addresses for directors and shareholders",
            "Company name choices",
            "Who will own what share of the company",
        ],
        "more": [
            ("Non-UK residents can form a UK company", "You do not need to live in the UK to be a director or shareholder of a UK limited company. You do need a UK registered office address, which we can arrange."),
            ("Identity verification at Companies House", "Companies House now requires directors and people with significant control to verify their identity. We guide you through it as part of the setup, so your company stays compliant."),
            ("After incorporation", "A UK company has yearly duties: a confirmation statement and annual accounts to Companies House, and a Corporation Tax return to HMRC. VAT registration may also be required depending on your sales."),
        ],
        "faqs": [
            ("Is a UK LTD good for selling on Amazon UK?", "It is a common choice for sellers who want a UK presence, a UK business bank account and simpler dealings with UK suppliers. We help you decide between a UK LTD and other options."),
        ],
    },
    "amazon-online-arbitrage": {
        "need": [
            "Your Amazon seller account and marketplace (Amazon.com, Amazon.co.uk and so on)",
            "Your monthly buying budget and how much risk you are comfortable with",
            "A card or payment method for buying stock from online retailers",
            "Where your stock will go before Amazon: your own address or a prep centre",
            "Brands or categories you are already approved for, if any",
        ],
        "more": [
            ("How Amazon online arbitrage works", "You buy discounted, genuine products from online retailers, have them delivered to you or a prep centre, then send them to Amazon FBA and sell them on existing listings. The profit is the gap between your buy price and the Amazon sale price after Amazon fees, prep and shipping."),
            ("Receipts are weaker than supplier invoices", "If a brand or customer complains about authenticity, Amazon usually wants invoices from a supplier or distributor. Retail order receipts are often not accepted for this, and they normally cannot be used for brand approvals either. That is why we check every product for brand complaint and IP risk before you buy."),
            ("No retailer-to-customer shipping", "Buying an item from another online store and having that store ship it straight to your Amazon customer is not allowed under Amazon's drop shipping policy. With online arbitrage, the stock comes to you or your prep centre first and is sold through FBA or shipped by you."),
        ],
        "faqs": [
            ("Can I use retail receipts if Amazon asks for invoices?", "Often not. Amazon generally asks for invoices from suppliers for authenticity and approval checks, and many sellers report that retail receipts are rejected. This is the main risk of online arbitrage, so we avoid brands that are known to complain about resellers."),
            ("Can I drop ship from another website to my Amazon buyer?", "No. Amazon's drop shipping policy does not allow buying from another online retailer and having that retailer ship directly to your customer. Products should come to you or your prep centre first."),
            ("Is online arbitrage a good way to move into wholesale later?", "It can be. Online arbitrage helps you learn how FBA, fees and pricing work with a smaller budget. Once you have steady sales and a company, wholesale from authorised suppliers gives you stronger invoices and repeatable stock."),
        ],
    },
    "amazon-wholesale": {
        "need": [
            "Your Amazon seller account and marketplace",
            "Your budget for the first stock order",
            "Your company details for supplier applications (LLC or LTD, resale certificate if you have one)",
            "Any brands or categories you want to avoid",
        ],
        "more": [
            ("How wholesale works", "You buy genuine branded products in bulk from the brand or its authorised distributors and sell them on existing Amazon listings. Profit comes from good buying, fast-moving products and smart pricing, not from creating a new brand."),
            ("Why supplier quality matters", "Amazon can ask for invoices at any time. Buying only from authorised sources protects your account from authenticity complaints and gives you the paperwork you need for brand approvals."),
            ("Check the supplier before the first order", "Amazon's own seller guide says sellers are responsible for selling authentic products, and suggests checking a supplier's business licence and, for branded goods, a brand authorisation letter. We also check the address, reviews and complaints before you pay. Retail-to-retail drop shipping is not allowed, and Amazon says auctions and liquidation are not valid sources of supply."),
            ("Invoices that work for brand approval", "For many restricted brands and categories, Amazon's seller guide asks for a purchase invoice from a manufacturer or distributor dated within the last 180 days, showing a combined purchase of at least 10 units, with your name and address matching your seller account. Requirements can differ by brand and category, so we check the exact request in Seller Central before you buy."),
            ("Winning the Featured Offer (Buy Box)", "Several sellers usually share one wholesale listing, and Amazon features the most competitive offers. Amazon says price, fast and reliable delivery, a good order experience and having stock all matter, and an out-of-stock item cannot be featured. We price and restock with this in mind instead of racing to the lowest price."),
            ("What the first months look like", "The early work is research, supplier applications and approvals, so the first orders take time. Some suppliers will not open an account for new sellers, and margins on wholesale products are often thin. Results vary, and we tell you honestly if a product or budget does not look workable."),
        ],
        "faqs": [
            ("How much money do I need to start wholesale?", "It depends on the products and suppliers' minimum orders. We look at your budget on the first call and suggest a realistic starting plan instead of a one-size-fits-all number."),
            ("Can you open supplier accounts for me?", "We find suppliers, prepare your applications and help you through approval. The account is in your company's name, so you stay in control."),
            ("Why won't some distributors open an account for me?", "Many distributors only work with registered businesses, and some ask for a company address, tax details or a resale certificate, or prefer sellers with a sales history. Having a proper company and complete paperwork ready makes approval more likely, though the supplier always decides."),
            ("Do I need a Professional selling plan?", "For a wholesale business it is the usual choice, because it allows bulk listing tools and selling to Amazon Business customers. Amazon lists the plan as a monthly fee plus selling fees; check the current fee on Amazon's pricing page."),
            ("Can you guarantee profit or the Buy Box?", "No. Amazon decides which offer is featured, and prices, competition and fees change. We aim for products with healthy demand and margins and show you the numbers before you buy."),
        ],
    },
    "3pl": {
        "need": [
            "What you sell, including size and weight of your products",
            "Expected monthly units or orders",
            "Which marketplaces you ship to (Amazon FBA, your own store, others)",
            "Any special prep: bundles, bubble wrap, expiry dates, labels",
        ],
        "more": [
            ("FBA prep in plain words", "Amazon has strict rules for labels, packaging and shipment preparation. A prep centre checks your stock, applies the right labels and packaging, and sends it to Amazon's warehouses so it is not refused or delayed."),
            ("Four countries, one team", "We offer 3PL in the UK, USA, UAE and Germany. Our sister company Prep Centers UK runs our London-based FBA prep and fulfilment."),
        ],
        "faqs": [
            ("Do you also send orders straight to customers?", "Yes. As well as Amazon FBA prep, we can store stock and send orders to customers who buy from your own website or other marketplaces."),
            ("Can you inspect stock before it goes to Amazon?", "Yes. We check quantities and visible condition on arrival and tell you about any problems before anything is sent to Amazon."),
        ],
    },
    "uk-vat": {
        "need": [
            "Your company or sole-trader details",
            "Your expected UK sales and where your stock is stored",
            "Passport and address details of the business owner",
        ],
        "more": [
            ("When VAT registration is needed", "UK businesses must register once their VAT-taxable turnover goes over the threshold. Overseas sellers who store goods in the UK, for example in Amazon's UK warehouses, generally have to register from their first UK sale, whatever their turnover."),
            ("After you register", "You charge VAT on taxable sales, keep digital records and file VAT returns, usually every quarter, under Making Tax Digital. We can set this up and keep you on track."),
        ],
        "faqs": [
            ("Does Amazon collect VAT for me?", "For some sales, such as many overseas sellers' sales to UK customers, Amazon collects and pays the VAT. That does not always remove your own registration duty, so we check your exact setup."),
        ],
    },
    "amazon-ppc": {
        "need": [
            "User access to your Seller Central and Advertising console",
            "Your product costs or target margins",
            "Your monthly ad budget",
            "Which products matter most to you right now",
        ],
        "more": [
            ("Profit first, not just sales", "We judge campaigns by profit after ad spend, not only by sales. That means cutting search terms that waste money and putting budget behind the ones that bring profitable orders."),
            ("Campaign types we manage", "Sponsored Products, Sponsored Brands and Sponsored Display, each with a clear job: finding new keywords, protecting your brand terms and bringing shoppers back."),
        ],
        "faqs": [
            ("Do I need Brand Registry for PPC?", "Sponsored Products works without it. Sponsored Brands and some other ad types need Brand Registry, which we can help you get through trademark registration."),
        ],
    },
    "walmart": {
        "need": [
            "Your business details (US or eligible overseas company) and tax information",
            "Your current marketplace sales history, if you have one",
            "The products you want to list and your stock and shipping plan",
        ],
        "more": [
            ("Approval comes first", "Walmart Marketplace reviews every seller application. A clear company profile, a track record on other marketplaces and good fulfilment plans all help the application."),
            ("Listings and fulfilment", "Once approved, we set up your catalogue, optimise listings for Walmart search and help you choose between shipping orders yourself and Walmart Fulfillment Services."),
        ],
        "faqs": [
            ("Can I sell on Walmart from outside the USA?", "Walmart accepts some international sellers, but the requirements depend on your country and business. We check your eligibility on the first call."),
        ],
    },
    "listing-optimization": {
        "need": [
            "The ASINs or listing links you want improved and the marketplace (Amazon.com, Amazon.co.uk and so on)",
            "Your Brand Registry status, if you have one (needed for A+ Content on branded products)",
            "Product facts we can trust: size, materials, what is in the box, certifications and care instructions",
            "Your current product photos and any brand guidelines",
            "Sessions and conversion data from Business Reports, if you can share it",
        ],
        "more": [
            ("Traffic problem or conversion problem?", "Low sales usually come from one of two places: not enough people see the listing, or people see it and do not buy. Search terms and the title help with the first; images, bullet points, A+ Content and reviews help with the second. We check your numbers first so the work goes where it matters."),
            ("Titles: clear beats long", "Amazon allows up to 200 characters in most categories but recommends keeping titles to about 80 characters or fewer. Shoppers on mobile see only the start, so we lead with what the product is and the details buyers filter by, not a pile of repeated keywords."),
            ("A+ Content eligibility", "Amazon says A+ Content needs a Professional selling account and a Brand Representative or Reseller role on a brand enrolled in Brand Registry (or generic products in your catalogue). It is free for eligible sellers. If you are not eligible yet, we can help with trademark and Brand Registry first."),
            ("Honest copy only", "We never add claims you cannot back up, such as medical benefits, fake certifications or 'best seller' wording. Claims like these can get a listing suppressed or removed, so every statement must match the real product."),
        ],
        "faqs": [
            ("What is Amazon listing optimization?", "It is improving the title, bullet points, description, backend search terms, images and A+ Content of a product page so it shows up for the right searches and turns more visitors into buyers."),
            ("Will optimization guarantee more sales?", "No. Price, reviews, stock and competition also matter. Optimization removes the problems on the page itself, and we track sessions and conversion before and after so you can see what changed."),
            ("I resell other brands' products. Can I still change the listing?", "Usually only the brand owner controls most of the listing content. Resellers can suggest changes, but Amazon may not accept them. We tell you upfront what you can and cannot change on each ASIN."),
            ("Do you copy competitors' listings?", "No. We study competitors to find gaps and keywords, but write original content. Amazon also advises writing original descriptions rather than copying manufacturer text."),
        ],
    },
    "amazon-private-label": {
        "need": [
            "Your budget for the first stock order, samples, branding and ads",
            "The marketplace you want to sell on (Amazon.com, Amazon.co.uk and so on) and your seller account status",
            "Any product ideas, categories or suppliers you already have in mind",
            "Your brand name idea and whether a trademark has been filed",
            "How involved you want to be day to day: fully managed or working alongside our team",
        ],
        "more": [
            ("Your brand, your trademark, your account", "Everything we build is in your name: the Amazon account, the brand, the trademark and the supplier relationships. If you ever stop working with us, the business stays with you."),
            ("Trademark and Brand Registry come early", "Amazon Brand Registry needs a registered trademark or a pending application from an approved office, and the brand name must be permanently on the product or packaging. Planning this before the first production run avoids reprinting packaging later."),
            ("Barcodes: buy them from GS1", "Amazon checks product UPCs against the GS1 database, so barcodes bought from cheap resellers can be rejected. If your own-brand product has no barcode, Amazon lets sellers apply for a GTIN exemption instead. FBA units also need the right Amazon or manufacturer barcode label."),
            ("Samples and quality checks before bulk orders", "We always get samples and agree clear specifications with the supplier before a bulk order. Poor quality leads to returns and bad reviews, which are much harder to fix after launch than before it."),
        ],
        "faqs": [
            ("How long does it take to launch a private label product?", "It depends on product research, supplier samples, production and shipping times, so there is no fixed timeline. We give you a realistic plan for your product once the supplier quotes and lead times are known."),
            ("Can you guarantee my product will sell?", "No. Nobody can honestly guarantee sales. We reduce the risk with demand and competition research, sample checks and a planned launch, and we tell you if the numbers do not make sense before you buy stock."),
            ("Do I need a UK or US company to sell private label?", "Not always, but many sellers use a US LLC or UK LTD for banking, payments and taxes. We can help you choose and set up the right one for your marketplace."),
        ],
    },
    "brand-registration": {
        "need": [
            "Your trademark registration or application number, and the trademark office it was filed with",
            "Who owns the trademark (person or company), so the application is made by the right owner",
            "Your Seller Central or Vendor Central login access, or permission to be added as a user",
            "A clear logo image and real photos of the product or packaging showing the brand name",
            "The product categories you sell in and the marketplaces where you want protection",
        ],
        "more": [
            ("The trademark comes first", "Amazon asks for an active registered trademark or a pending application from an approved government trademark office, as a word mark or a design mark with words, letters or numbers. The brand name you enrol must match the trademark exactly. If you have no trademark yet, we can help with trademark registration first."),
            ("The brand must be on the product", "Amazon says the brand name must be permanently affixed to the product or its packaging. Stickers, labels and tags do not count, and mockups or edited images are not accepted. Check this before your production run so you do not have to reprint packaging."),
            ("Only the trademark owner can enrol", "Amazon requires the trademark owner to submit the application. If an agency like ours helps you, the owner enrols the brand and then adds us as a user. The brand and the account always stay in your name."),
            ("The verification step", "After you apply, Amazon contacts the trademark correspondent listed with the trademark office (often the attorney who filed it) to confirm the application. Amazon's guidance says this must be confirmed within 7 days or the application is declined and has to be sent again, so tell your attorney to expect it."),
        ],
        "faqs": [
            ("Does Amazon Brand Registry cost money?", "Amazon says there is no cost to enrol. You may still pay for the trademark itself, and some tools such as Sponsored Brands ads have their own costs."),
            ("How long does Brand Registry approval take?", "There is no fixed time. Amazon says approval can take several weeks or longer if you already have a trademark, and longer if your trademark is still pending. A complete, accurate application avoids extra delays."),
            ("Can I enrol with a pending trademark?", "In many cases, yes. Amazon accepts pending applications from approved trademark offices, and its IP Accelerator program lets brands enrol once an application is filed through one of its listed law firms."),
            ("Do I need a seller account to enrol?", "No. Amazon allows brands to enrol even if they do not sell on Amazon, but features such as A+ Content and Brand Stores need a selling account."),
        ],
    },
    "trademark-registration": {
        "need": [
            "The brand name, and your logo if you want to protect it too",
            "The products you sell or plan to sell, so we can choose the right classes and goods",
            "Who will own the trademark (you personally or your company), with the owner's full name and address",
            "The countries or Amazon marketplaces where you sell or plan to sell",
            "Any earlier trademark filings or office letters for this brand",
        ],
        "more": [
            ("Search before you file", "A trademark office can refuse a name that is too close to an existing mark for similar goods, and a third party can oppose it. A search before filing costs far less than a refused application or a rebrand after your packaging is printed."),
            ("A trademark protects one country or region", "A UK trademark protects your brand in the UK and the Isle of Man only, and a US trademark protects it in the United States. File where you sell. Amazon Brand Registry accepts trademarks from approved government offices, so the office should match the marketplaces you care about."),
            ("Sellers outside the US need a US attorney for USPTO filings", "Since August 3, 2019, the USPTO requires foreign-domiciled applicants, such as sellers living in Pakistan, the UK or the UAE, to be represented by a lawyer licensed in the United States. Every applicant must also give a real domicile address. We work with US-licensed attorneys for these filings."),
            ("What happens after a UK filing", "GOV.UK says the UK Intellectual Property Office sends an examination report within 2 to 3 weeks, you have 2 months to resolve any objections, and the application is then published for 2 months so others can oppose it. With no issues, a UK trademark is usually granted around 3 to 4 months after you apply, and it lasts 10 years before renewal."),
            ("You can start Brand Registry while you wait", "Amazon accepts a pending trademark application for Brand Registry in many cases, so you do not always have to wait for registration. The brand name you enrol must match the trademark exactly, so file the name exactly as it appears on your product."),
        ],
        "faqs": [
            ("How long does trademark registration take?", "It depends on the office. In the UK, GOV.UK says it usually takes around 3 to 4 months if there are no issues. US applications usually take longer, often many months. Objections or oppositions add time in both."),
            ("Should I register a word mark or a logo?", "For most sellers the brand name as a word mark comes first, because it protects the name in any font or style and is what Amazon Brand Registry matches against. A logo can be filed as well if it is an important part of your brand."),
            ("Can you guarantee my trademark will be approved?", "No. The trademark office decides. We search for conflicts first and tell you honestly about any risk before you file, so you can choose a stronger name if needed."),
            ("Who owns the trademark?", "You do. The application is filed in your name or your company's name, never ours."),
        ],
    },
}
