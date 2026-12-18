"""ProductPilot FAQ content (17 Dec 2026).
Original Q&A. Honest affiliate wording: accounts are being set up, so links
may earn a commission once affiliate accounts are active — no claim of
Amazon Associates approval.
"""

# (section_heading, [(question, answer_html), ...])
FAQ_SECTIONS = [
 ("About ProductPilot", [
  ("What is ProductPilot?",
   "ProductPilot is a research-based buying-guide site covering fourteen categories — electronics, kitchen and home gadgets, camera and drones, gaming, sports and outdoors, baby products, wedding, Kindle and books, health and fitness, home and living, beauty, toys, automotive, and pet supplies. Instead of listing everything a retailer sells, we publish short, curated picks with plain-language pros and cons, an approximate price, and an honest note on who each product is for — and who should skip it. We also publish short, original tech news updates so a new launch does not catch you just after you have bought the older model."),
  ("How do you choose the products you recommend?",
   "Every pick goes through the same process. First we compare manufacturer specifications side by side, because that is where quiet downgrades hide. Then we check current prices across retailers, since a good product at a bad price is still a bad buy. Finally we look for the praise and complaints that repeat across real owner reviews — one angry review means little, but fifty owners reporting the same loose hinge or short battery is a pattern worth telling you about. Products that fail on value, reliability signals, or basic honesty about their specs do not make the list, and our guides include a short section on what we do not recommend and why."),
  ("Do you test products in a laboratory?",
   "No, and we will not pretend otherwise. ProductPilot is research-based, not lab-based: we do not claim hands-on testing we have not done. Where evidence is thin or mixed, the guide says so. We would rather be honest about how a recommendation was reached than decorate it with fake test scores, because you are spending real money based on what you read here. If our process changes in future, the guides will say so clearly."),
  ("Who runs ProductPilot?",
   "ProductPilot is built and edited by MD Munjurul Islam, a software engineering graduate and developer from Bangladesh with a long-standing interest in cameras and consumer technology. You can read more on our <a href=\"/about/\">About page</a>, and corrections are always welcome — see the contact section below."),
 ]),
 ("Prices and availability", [
  ("Are the prices on ProductPilot exact?",
   "No. Prices shown on our pages are approximate, were checked in December 2026, and may change at any time. Retailers run sales, end promotions, and adjust prices by region and seller, sometimes several times in a week. Treat our price as a realistic guide to what you should expect to pay, then confirm the live price, the seller, and the delivery cost on the retailer's own page before you order. If a live price is far above the figure in our guide, the pick may no longer be good value — wait for a sale or choose the next recommendation."),
  ("Why do you show three retailers for every product?",
   "Because the best place to buy depends on where you live and how patient you are. Amazon usually offers the fastest delivery and the simplest returns. eBay can be cheaper, especially for older models and open-box stock, but seller quality varies, so check feedback before ordering. AliExpress often has the lowest headline price, in exchange for longer shipping times. Showing Amazon, eBay, and AliExpress side by side lets you make that trade-off yourself instead of us making it for you."),
  ("A product in a guide is out of stock. What should I do?",
   "Stock changes constantly, and a sold-out pick does not mean the advice was wrong — it usually means other buyers agreed with it. Check the other two retailer links first, since availability differs by marketplace. If it is gone everywhere, look at the next pick in the same guide: our lists are ordered so the alternatives are genuinely good, not filler. Avoid paying a large premium to a third-party seller for a discontinued model; the newer replacement is almost always the better buy at that point."),
 ]),
 ("Affiliate links and disclosure", [
  ("How does ProductPilot make money?",
   "ProductPilot is reader-supported. Some links on our pages may earn us a commission. Our AliExpress affiliate account is active, so AliExpress links may earn us a commission; other retailer programs are still being set up, and we describe the arrangement honestly rather than claiming approvals we do not yet have. When a commission is earned, it is paid by the retailer out of their margin — it never adds anything to the price you pay. Commissions help cover hosting, research time, and keeping guides updated."),
  ("Does earning a commission change your recommendations?",
   "No. A commission is only paid when a reader buys and keeps a product, so recommending something poor that gets returned earns us nothing and costs us your trust. That is why our guides list cons alongside pros, name who should skip each pick, and include products we actively do not recommend. We do not accept payment for positive coverage, and if a brand ever sent a product for review, the guide would disclose it. The full policy is on our <a href=\"/affiliate-disclosure/\">Affiliate Disclosure page</a>."),
  ("Do affiliate links cost me anything extra?",
   "Nothing at all. Whether you click our link or type the retailer's address yourself, the price, delivery options, and returns policy are exactly the same. The only difference is that the retailer can tell the visit came from ProductPilot, which is how the commission gets credited."),
 ]),
 ("Shipping, returns, and warranties", [
  ("Who ships my order, and who handles returns?",
   "The retailer you buy from — Amazon, eBay, or AliExpress — handles payment, shipping, delivery, returns, and refunds. ProductPilot never sells products directly and never sees your payment details. That is good news for you: you get the retailer's own buyer protection and returns window. Before ordering, check the delivery estimate for your country, any import duties that may apply, and the returns period, because these differ by retailer, seller, and region. Keep your order confirmation and packaging until you are sure you are keeping the product."),
  ("What about warranties?",
   "Warranty terms come from the manufacturer and the seller, not from ProductPilot. Many electronics include a one-year manufacturer warranty, but coverage can be limited to the country of purchase, which matters if you import. For higher-value items such as cameras and tablets, check whether the listing is sold by the brand or an authorised seller, and whether the warranty is valid where you live. Registering the product with the manufacturer after purchase, where offered, makes any future claim much smoother."),
 ]),
 ("Contact and corrections", [
  ("How can I contact ProductPilot?",
   "Email us at <a href=\"mailto:hello@getproductpilot.site\">hello@getproductpilot.site</a>. We read every message. The most useful things to send are corrections to a guide, a price that has moved a long way from what we published, or a product category you would like us to cover. For questions about a specific order, delivery, or refund, contact the retailer you bought from — they hold your order details and we do not."),
  ("Can I suggest a product or a guide?",
   "Yes, please do. Reader requests help us decide what to research next, especially in categories like wedding, baby products, and automotive where needs vary a lot by country and budget. Suggesting a product does not guarantee a positive recommendation — it goes through the same research process as everything else — but it does guarantee we will look at it properly."),
  ("How do I get new guides and deal alerts?",
   "Use the subscribe box on our homepage. Honest note: we do not run a mailing-list server yet, so subscribing opens your own email app with a pre-filled message to us — press send there and you are on the list. We will never claim a signup worked before it really did, and we send short alerts only when there is a new guide or a genuinely good deal, never spam."),
 ]),
]

# Category FAQ sections: slug -> [(question, answer), ...] (plain text answers)
CATEGORY_FAQS = {
 "electronics": [
  ("How long will a budget tablet or earbuds actually last?",
   "For tablets, software updates decide lifespan more than hardware: a model with several years of promised updates stays safe for banking and school apps far longer than a faster tablet abandoned after one year. For earbuds, battery wear is the limit — expect the case and buds to hold noticeably less charge after two to three years of daily use, which is why we favour models with good starting battery life and replaceable ear tips."),
  ("Should I wait for a sale before buying electronics?",
   "Usually, yes. Tablets, earbuds, and similar electronics are discounted so often that the sale price is effectively the real price, and paying full list price is rarely necessary. If a pick in our guide is well above the approximate price we published, wait a few weeks or check the other retailers — the same product is often on promotion somewhere."),
  ("What extra costs should I budget for?",
   "Add the accessories the box leaves out: a case and stylus for a tablet, spare ear tips or a charging cable for earbuds, and possibly a faster charger, since many devices no longer include one. Storage upgrades matter too — buying the larger capacity now is normally cheaper than fighting a full device for years. Our guides flag these costs so the headline price does not surprise you later."),
  ("Is a no-name brand ever worth it in electronics?",
   "Occasionally, for simple accessories, but rarely for anything with a battery, a screen, or software. Unknown brands often quote inflated battery or brightness figures, offer no update policy, and disappear when you need a spare part. A known brand's previous-generation model on sale is almost always the safer spend."),
 ],
 "kitchen": [
  ("What size air fryer or kettle do I really need?",
   "Buy for the meals you cook most weeks, not for holidays. A 4-quart air fryer suits one or two people; families should look at 6 quarts or a dual-basket model. For kettles, 1.7 to 1.8 litres covers most households, while a smaller 1-litre kettle boils faster and wastes less energy if you mostly make single cups."),
  ("What makes a kitchen gadget worth its counter space?",
   "Weekly use and easy cleaning. A gadget that is annoying to wash ends up in a cupboard, however clever it is. Look for removable, dishwasher-safe parts, a footprint that fits your storage, and controls you can understand without the manual. Preset counts matter far less than wattage, maximum temperature, and build quality."),
  ("Are cheap kitchen appliances a false economy?",
   "Often. The cheapest models tend to use thinner coatings that flake, weaker hinges, and no available spare parts, so a small failure means replacing the whole unit. Spending a little more on a brand with a real warranty and replacement baskets, filters, or lids usually costs less over three years than buying twice."),
  ("Do I need to check voltage before ordering?",
   "Yes, especially when importing. Kitchen appliances draw a lot of power and are built for a specific voltage — commonly 110-120V in North America and 220-240V in Europe and much of Asia. A kettle or air fryer made for the wrong voltage will perform badly or fail, and plug adapters do not fix voltage. Check the listing carefully before ordering from another region."),
 ],
 "camera-drones": [
  ("How much should a beginner budget for a first camera kit?",
   "More than the camera body price. A working kit needs a lens, a fast memory card, a spare battery, and a bag, which together typically add 30 to 60 percent to the body cost. Our camera guide prices complete kits for exactly this reason — a cheap body that leaves nothing for a lens is a paperweight, not a bargain."),
  ("Do megapixels matter when choosing a camera?",
   "Far less than marketing suggests. For beginners, autofocus quality, lens choice, and how the camera feels in your hand affect your photos more than the difference between 24 and 33 megapixels. Money saved by ignoring megapixel races is better spent on a brighter lens, which improves low-light photos and background blur in a way extra pixels never will."),
  ("Should I buy a camera or just use my phone?",
   "If you mostly share photos online in good light, a modern phone is genuinely enough. A dedicated camera earns its cost when you shoot in low light, want real background blur, need reach with a telephoto lens, or plan to grow into video. Our guide is honest about this line so you do not buy gear your phone already replaces."),
  ("What should I check before buying a drone?",
   "Local rules first: registration, weight limits, and where you are allowed to fly vary by country and city, and a drone you cannot legally fly is money wasted. Then check flight time per battery (and the price of spares), obstacle sensing, and whether the camera quality matches what you will actually publish. Budget for extra batteries — one is never enough."),
 ],
 "gaming": [
  ("Will a controller work with my PC, phone, and console?",
   "Compatibility is the first thing to check, because it is not universal. Many third-party controllers work with PC, Android, iOS, and Nintendo Switch but not PlayStation or Xbox, due to licensing. Our picks state exactly which platforms each controller supports, including whether it connects by Bluetooth, a USB receiver, or cable, so you do not discover a mismatch after ordering."),
  ("Is a wired or wireless controller better?",
   "Wireless is more comfortable for couch and phone gaming, and modern models have latency low enough that most players cannot feel it. Wired still wins for competitive play, never needs charging, and is usually cheaper. If you choose wireless, check battery life and whether it can keep playing while charging — a controller that dies mid-session with no cable option is a common budget-model trap."),
  ("What gaming accessories are actually worth buying first?",
   "A controller you find comfortable, then a headset if you play with others. Everything else — stands, skins, premium cables — is optional. For headsets, microphone clarity and comfort over two hours matter more than surround-sound marketing. Spend on the things your hands and ears touch every session before decorating the setup."),
  ("Should I buy last-generation gaming gear on sale?",
   "Often, yes. Controllers, headsets, and accessories from the previous generation frequently drop sharply in price while working perfectly well, especially on PC. Just confirm platform support for your current system and check that replacement parts, like ear cushions or cables, are still available."),
 ],
 "sports-outdoors": [
  ("How do I choose outdoor gear that will actually last?",
   "Look at materials and repairability before features. Reinforced stitching, metal rather than plastic clips, and available spare parts separate gear that survives seasons from gear that survives one trip. Owner reviews are especially useful here: repeated complaints about zips, straps, or leaks are a reliable warning sign we weigh heavily in our picks."),
  ("What size or capacity should I buy?",
   "Fit beats specifications outdoors. Shoes should be tried with the socks you will hike in and a little room for feet swelling on long days; tents are honestly one person smaller than their label if you want comfort and gear storage; bottles and packs should match the longest day you realistically do, not the longest you imagine. Our guides note where sizing runs small or generous."),
  ("Is expensive outdoor gear worth it for beginners?",
   "Not at first. Beginners are better served by solid mid-range gear while they learn what they actually use, then upgrading the one or two items that limit them. The exceptions are safety-related basics — lighting, footwear, and weather protection — where very cheap versions can fail when it matters. Our sports picks focus on that honest middle ground."),
  ("How should I care for outdoor equipment?",
   "Clean and fully dry gear before storing it, keep it out of prolonged direct sunlight, and store tents and sleeping gear loosely rather than compressed. A few minutes of care after each trip prevents mould, coating damage, and zip failures, and easily doubles the life of most equipment."),
 ],
 "kindle-books": [
  ("Kindle or Kobo — which e-reader should I choose?",
   "Choose by bookstore, not just hardware. Kindle suits readers who buy from Amazon and want the largest catalogue and frequent book deals. Kobo suits readers who borrow library books through services like OverDrive in supported countries, or who prefer open formats. Both have excellent screens; the library you will actually use matters more than small hardware differences."),
  ("How much storage does an e-reader need?",
   "Far less than phones. A standard 16GB model holds thousands of books, so storage only becomes a question if you listen to many audiobooks or read large graphic novels and PDFs. Most readers should spend the difference on the better screen or warm light instead of extra gigabytes they will never fill."),
  ("Is the Paperwhite worth more than the basic Kindle?",
   "For most readers, yes. The larger, sharper screen, adjustable warm light, and waterproofing make long reading sessions noticeably more comfortable, especially at night and outdoors. The basic model remains a good choice for a tight budget or as a first e-reader, and our guide explains the trade-off honestly rather than pushing the pricier model by default."),
  ("Can I read books I already own on an e-reader?",
   "Usually, yes. Both Kindle and Kobo accept common ebook formats sent from your computer or email, and free classics are widely available. Files locked to another store's copy protection may not transfer, so check before assuming a whole library moves with you. A book light, also in our picks, remains the cheapest upgrade for reading printed books at night."),
 ],
}

CATEGORY_FAQS["baby-products"] = [
  ("What baby products do new parents actually need first?",
   "A safe sleep space, a correctly fitted car seat, feeding basics, nappies and wipes, and washable clothes cover the first weeks. Most other products solve problems you may never have, so buy them after your routine shows the need. Our picks focus on that certified, daily-use core rather than gadgets marketed to first-time-parent anxiety."),
  ("Is it safe to buy baby products second-hand?",
   "Often, for clothes, carriers and playards in good condition — but never for car seats with an unknown crash history, and never for sleep products with worn, missing or recalled parts. Check recall lists, expiry dates, buckles and straps before trusting any hand-me-down, and wash everything thoroughly before use."),
  ("How do I choose the right size for carriers and sleep sacks?",
   "By your baby's weight and length, not the age printed largest on the box. Manufacturers publish weight limits for safety and fit, and babies reach them at very different ages. For sleep sacks, also match the TOG rating to your room temperature so your baby is neither overheated nor cold."),
  ("What should I check before buying bottles and feeding gear?",
   "That every part comes apart for cleaning, replacement nipples and valves are easy to find in every flow size, and the material is clearly stated. Buy small quantities first: babies have preferences, and the bottle one baby loves another refuses completely."),
]
CATEGORY_FAQS["wedding"] = [
  ("What should couples put on a wedding registry first?",
   "Things used every week in your actual first home: good knives, cookware sized for two, luggage, a vacuum that works, and bedding you would buy yourselves. Register for your real routine upgraded, not for formal entertaining you may never do, and mix price points so every guest can choose comfortably."),
  ("How many registry items is enough?",
   "More than the guest count, spread across price levels, so late shoppers still have real choices. Include useful smaller items alongside the heirloom pieces, and use group gifting for one expensive item rather than expecting a single guest to carry it."),
  ("What wedding items should we rent instead of buy?",
   "Almost everything used only on the day: arches, signage, specialty glassware and most venue decor. Renting avoids storage, transport and resale hassle, and the money saved is better spent on weekly-use quality for your home together."),
  ("What if we receive duplicates or change our minds?",
   "Keep packaging and gift receipts until after the wedding, and check each retailer's return window and registry completion discount. Duplicates are normal; exchanging calmly for the basics you still need is exactly what those policies exist for."),
]
