# ProductPilot content — edit here. Affiliate tracking IDs go in ONE place below.
# Leave empty until Munjurul opens the accounts (Amazon Associates planned).
AFFILIATE_TAGS = {"amazon": "", "ebay": "", "aliexpress": ""}
# Real tracked affiliate links generated in retailer portals (AliExpress approved 17 Dec 2026).
# Key = exact product name; value = {"aliexpress": generated link}
TRACKED_LINKS = {
 "Ninja DZ201 Foodi 6-in-1 2-Basket Air Fryer": {"aliexpress": "https://s.click.aliexpress.com/e/_c3SmjFHR"},
}
SITE = "https://getproductpilot.site"
UPDATED = "December 18, 2026"

CATEGORIES = [
 {"slug":"kitchen","name":"Kitchen","tagline":"Air fryers, kettles and small appliances that earn their counter space.","icon":"🍳","color":"#f97316"},
 {"slug":"camera-drones","name":"Camera & Drones","tagline":"Beginner cameras, tripods and creator gear, explained simply.","icon":"📷","color":"#0ea5e9"},
 {"slug":"electronics","name":"Electronics","tagline":"Tablets, earbuds and everyday tech worth your money.","icon":"🎧","color":"#8b5cf6"},
]

def P(name,price,specs,pros,cons,who,notwho,verdict,added=None):
    # added="YYYY-MM-DD" on every NEW product: homepage Hot Products is
    # newest-first by this date, so daily additions surface automatically.
    return dict(name=name,price=price,specs=specs,pros=pros,cons=cons,who=who,notwho=notwho,verdict=verdict,added=added)

GUIDES = [
 dict(slug="best-budget-air-fryers-small-kitchens",cat="kitchen",title="Best Budget Air Fryers for Small Kitchens (2026)",
  desc="Five compact, affordable air fryers compared on size, capacity, cleaning and owner reviews — research-based picks for small kitchens.",
  intro="A small kitchen needs an air fryer that cooks for one to three people without swallowing the counter. We compared published specs, prices checked in December 2026, and patterns across thousands of owner reviews. We do not claim hands-on lab testing — these are research-based editorial picks, and we say plainly where each model falls short.",
  picks=[
   P("Ninja AF101 4-Quart","~$90","4 qt · 1,550W · up to 400°F",["Proven design with a huge owner-review base","Ceramic-coated basket owners say lasts well","Compact footprint for its capacity"],["No viewing window","Max 400°F, lower than some rivals"],"Couples and small families who want the safest all-round pick.","Families of four or more — look at a 6-quart model instead.","The default recommendation: boring in the best way, and priced fairly on sale."),
   P("COSORI TurboBlaze 6-Quart","~$90","6 qt · 1,725W · 90–450°F",["Fast, quiet DC-motor fan","450°F ceiling for better browning","Great value when discounted"],["Bigger footprint than 4-quart models","App features add complexity some won't use"],"Anyone cooking for three to five people.","Tiny counters where every inch matters.","If you have the space, this is the most fryer per dollar here."),
   P("COSORI Pro LE 5-Quart","~$80–100","5 qt · 1,500W · 9 presets",["Generous capacity for the price","450°F max and shake reminder","Simple preset controls"],["Check model number if buying second-hand (older Cosori models were recalled in 2023)","Basket coating needs gentle cleaning"],"Budget buyers who still want 5 quarts.","Buyers who want a viewing window.","Strong feature-per-dollar pick; buy new from a reputable seller."),
   P("Chefman TurboFry 3.6-Quart","~$53","3.6 qt · compact basket",["One of the cheapest credible options","Small footprint","Simple controls"],["Smaller capacity","Fewer presets and lower max temp than Cosori rivals"],"One or two people on a tight budget.","Anyone batch-cooking for a family.","A real air fryer for about fifty dollars — just keep portions small."),
   P("Dash Tasti-Crisp 2.6-Quart","~$50","2.6 qt · dorm-friendly size",["Truly small — fits dorms and studio kitchens","Very simple dial controls","Low price"],["One person's portion at a time","Basic features only"],"Students and solo cooks.","Couples who cook together nightly.","Only buy this size if space, not appetite, is the limit."),
  ],
  avoid="We don't recommend no-name fryers with no published wattage, no replacement baskets, and no real warranty — the savings vanish the first time the coating peels. Also skip oversized dual-basket models for a small kitchen; you will stop using what you have to store.",
  faq=[("What size air fryer for two people?","A 4-quart basket comfortably cooks dinner for two. Go 5–6 quarts if you like leftovers or cook whole vegetables."),
       ("Do air fryers use much electricity?","Most budget models draw 1,500–1,750W but cook fast, so a typical session uses less energy than heating a full oven."),
       ("Are prices here exact?","No — prices were checked in December 2026 and change often. Always confirm the live price before buying.")]),
 dict(slug="best-electric-kettles-under-50",cat="kitchen",title="Best Electric Kettles Under $50 (2026)",
  desc="Fast-boiling, clean-tasting electric kettles under $50 compared: stainless vs glass, temperature control, and what owners report after a year.",
  intro="Under $50, the differences that matter are what touches your water, how fast it boils, and whether the lid still works after a year. Picks below are research-based, using manufacturer specs and owner-review patterns, with prices checked in December 2026.",
  picks=[
   P("Mueller Ultra 1.8L Glass Kettle","~$25–40","1.8L · 1,500W · borosilicate glass",["Huge owner base, consistently well rated","Fast boil, auto shut-off, boil-dry protection","Removable limescale filter"],["Glass shows limescale — descale regularly","No temperature settings"],"Most people who just want boiling water fast.","Tea drinkers who need precise temperatures.","The value benchmark: hard to justify spending more for boil-only use."),
   P("COSORI 1.7L Stainless Steel Kettle","~$32","1.7L · 1,500W · stainless interior",["No plastic contact with water","Clean taste, premium matte finish","Wide mouth is easy to fill and clean"],["Heavier than plastic kettles","Lid condensation can drip"],"Anyone who cares about materials and looks.","Buyers wanting temperature presets at this price.","The best-looking, cleanest-tasting boil-only kettle here."),
   P("Hamilton Beach Variable Temperature Kettle","~$40","1.7L · 5–6 presets · keep-warm",["Real temperature presets for tea and coffee","30-minute keep-warm","Strong value for the feature set"],["More buttons to learn","Plastic parts in the lid area"],"Tea and coffee drinkers on a budget.","People who only ever boil for instant noodles.","Temperature control used to cost $100+; this is the budget way in."),
   P("COSORI Gooseneck Kettle CO108-NK","~$30–40","0.8L · 1,000W · 5 presets",["Precision gooseneck pour for pour-over coffee","Temperature presets and keep-warm","Stainless interior"],["Small 0.8L capacity","Slower than 1,500W kettles"],"Pour-over coffee fans.","Families boiling water for everyone at once.","A specialist tool — excellent at its one job."),
   P("Chefman Lightning 1.8L","~$45","1.8L · rapid-boil design",["Large capacity","Often discounted below list price","Simple, family-friendly controls"],["Fewer long-term reviews than Mueller/Cosori","No temperature control"],"Larger households wanting capacity.","Minimalists who want the smallest footprint.","Buy it on sale; at full price the Mueller wins."),
  ],
  avoid="We don't recommend kettles with plastic interiors that owners say flavour the water, or models with no auto shut-off. If a listing hides the wattage and materials, skip it.",
  faq=[("Glass or stainless steel?","Glass lets you see limescale and water level; stainless hides scale and feels sturdier. Both taste cleaner than plastic interiors."),
       ("Is 1,500W fast enough?","Yes — about a litre in roughly three minutes, typical for US models."),
       ("Do I need temperature control?","Only if you brew delicate teas or pour-over coffee. For boiling water, save the money.")]),
 dict(slug="best-budget-mirrorless-cameras-beginners",cat="camera-drones",title="Best Budget Mirrorless Cameras for Beginners (2026)",
  desc="Canon EOS R50, Sony ZV-E10 and rivals compared for first-time buyers: autofocus, 4K video, lens costs and total kit price.",
  intro="Your first mirrorless camera should make focusing easy and leave budget for a lens, card and spare battery. We compared manufacturer specs, December 2026 kit prices, and long-term owner feedback. These are research-based picks, not lab scores.",
  picks=[
   P("Canon EOS R50 (18-45mm kit)","~$700–850 kit","24.2MP APS-C · uncropped 4K30 · viewfinder + flip screen",["Excellent autofocus that just works","Viewfinder and flip-out touchscreen","Clean colours straight out of camera"],["Canon RF-S lens range is smaller and pricier","Small grip for large hands"],"Beginners shooting both photos and video.","Creators who need 4K60 or cheap third-party lenses.","The best all-round first camera for most people."),
   P("Sony ZV-E10 (16-50mm kit)","~$650–750 kit","24.2MP APS-C · 4K30 · flip screen, no viewfinder",["Huge, affordable E-mount lens selection","Great video features and product-showcase focus","Compact and light"],["No viewfinder or in-body stabilization","Older sensor than newer rivals"],"Video-first beginners and vloggers.","Photographers who shoot outdoors in bright sun all day.","The smarter long-term system if lenses matter more than a viewfinder."),
   P("Canon EOS R100 (kit)","~$450–500 kit","24.1MP APS-C · viewfinder · 4K24 cropped",["Lowest price with a real viewfinder","Simple, friendly menus","Good stills quality"],["Cropped, limited 4K video","Fixed rear screen"],"Tight budgets focused on photos.","Anyone serious about video.","A fine photo camera; video shooters should save for the R50."),
   P("Sony ZV-E10 II","~$999 body / ~$1,300 kit","26MP APS-C · 4K60 · bigger battery",["Much better battery and video specs","10-bit recording for colour grading","Same deep lens ecosystem"],["Costs far more than the original ZV-E10","Still no viewfinder"],"Creators who will grow into paid video work.","True beginners — it eats the lens budget.","Excellent, but only stretch here if video is the whole point."),
   P("Nikon Z50 II","~$850 body","20.9MP APS-C · strong ergonomics",["Comfortable grip and controls","Fast, capable autofocus","Room to grow as skills improve"],["Lens selection smaller than Sony","Kit pricing less discounted"],"Beginners who want a camera that feels serious.","Buyers chasing the absolute lowest price.","The enthusiast-leaning pick in this price band."),
  ],
  avoid="We don't recommend buying a body with no money left for a lens, fast SD card and spare battery — budget roughly 30–60% on top of the body for a usable kit. Also avoid ancient DSLR kits sold at mirrorless prices.",
  faq=[("Canon R50 or Sony ZV-E10?","R50 for photos plus video and a viewfinder; ZV-E10 for video-first shooting and cheaper lenses."),
       ("How much should a beginner spend in total?","Plan the kit price plus a card, spare battery and bag — often $150–250 extra."),
       ("Is APS-C enough?","Yes. For learning, travel and social media, APS-C quality is excellent and lenses stay affordable.")]),
 dict(slug="best-camera-tripods-under-100",cat="camera-drones",title="Best Camera Tripods Under $100 (2026)",
  desc="K&F Concept, Manfrotto and Neewer tripods under $100 compared on height, folded size, load rating and head type.",
  intro="A tripod's job is simple: hold your camera still, at the height you need, without being a pain to carry. We compared manufacturer specs and owner feedback, with typical December 2026 prices. Research-based picks — no fake lab claims.",
  picks=[
   P("K&F Concept 64-inch Aluminum Tripod","~$43–60","163cm max · ~1.15kg · Arca-Swiss plate",["Best value we found for a first tripod","Standard Arca-Swiss quick-release plate","Folds to about 39cm"],["Advertised load ratings are optimistic — stay well under them","Ball head is basic for smooth video pans"],"Mirrorless and entry DSLR owners.","Heavy telephoto lenses or pro video work.","The default first tripod: cheap, light, and uses the right plate standard."),
   P("Manfrotto Compact Advanced","~$70–90","~165cm max · ~1.5kg · ball head",["Trusted brand with real support","Sturdy for mirrorless kits","Smooth, simple operation"],["Heavier than K&F rivals","Proprietary plate on some versions"],"Buyers who want a big-brand tripod.","Ultralight hikers counting grams.","Pay a bit more for brand confidence and build."),
   P("SmallRig CT-10 71-inch","~$56","71-inch class · monopod conversion",["Tall reach for the price","Leg converts to a monopod","Creator-friendly design"],["More parts to learn","Check head type matches your shooting"],"Tall shooters and hybrid photo/video creators.","Anyone wanting the smallest folded size.","Height plus flexibility at a fair price."),
   P("Neewer Basics TP12","~$38","Budget aluminum · phone mount often included",["Very affordable","Good for phones and light cameras","Widely available"],["Light-duty build","Less stable fully extended in wind"],"Phone creators and casual use.","Expensive cameras in rough conditions.","Fine for a phone; don't trust it with heavy glass."),
   P("Joby GorillaPod 3K Kit","~$50–70","Flexible legs · ~25cm folded",["Wraps around railings and branches","Tiny travel size","Great for vlogging angles"],["Not a full-height tripod","Ball head limits with heavier kits"],"Travel vloggers and tabletop shooting.","Landscape photographers needing eye-level height.","A brilliant second support, not your only tripod."),
  ],
  avoid="We don't recommend $15 no-name tripods for a real camera — one fall costs more than the savings. Also treat every load rating as marketing: keep your kit well under the stated limit.",
  faq=[("How tall should my tripod be?","Aim for eye level without raising the centre column much — around 160cm+ for most adults."),
       ("Ball head or video head?","Ball heads are fast for photos; video heads pan smoothly. Hybrid creators should check head type before buying."),
       ("Carbon fiber under $100?","Occasionally on sale, but aluminum at this price is usually sturdier per dollar.")]),
 dict(slug="best-budget-tablets-for-students",cat="electronics",title="Best Budget Tablets for Students (2026)",
  desc="iPad (A16), Galaxy Tab A9+/A11+ and Lenovo Tab M11 compared for notes, reading, classes and total cost with pen and case.",
  intro="Students need a tablet that handles notes, PDFs, classes and video for years — without the accessories doubling the price. We compared specs, update policies and December 2026 prices. Research-based picks, honest about trade-offs.",
  picks=[
   P("Apple iPad (A16) 128GB","~$379–449 (often on sale)","11-inch · A16 chip · 128GB base",["Fastest chip here, years of updates","Best study-app library","128GB base storage"],["Pen and keyboard cost extra","List price rose — buy on sale"],"Students who can catch a sale and want longevity.","The tightest budgets.","The best student tablet overall if the sale price is right."),
   P("Samsung Galaxy Tab A11+","~$200–250","11-inch 90Hz · 128GB + microSD",["Strong value Android pick","Expandable storage","Long update promise for the class"],["Pen support/accessories vary by bundle","Speakers and build are mid-range"],"Android users wanting value.","iPhone owners deep in Apple apps.","The Android sweet spot for students in 2026."),
   P("Samsung Galaxy Tab A9+","~$130–170 on sale","11-inch 90Hz · Snapdragon 695",["Very cheap on sale","Full Google Play Store","microSD expansion"],["Older model, fewer updates left","Base 64GB fills quickly"],"Streaming, reading and light classwork.","Heavy note-taking or multitasking for years.","A bargain screen — choose 128GB if you can."),
   P("Lenovo Tab M11","~$150–179","11-inch 90Hz · pen bundles available",["Pen bundles make note-taking cheap","Good split-screen for study","Affordable accessories"],["Slower chip than iPad/Tab A11+","Software updates shorter than Samsung/Apple"],"Handwritten notes on a budget.","Students needing desktop-class apps.","The note-taking value pick when the pen is in the box."),
   P("Amazon Fire HD 10","~$100–155","10.1-inch · Fire OS",["Cheapest usable big screen","Great for video and reading","Often under $100 on sale"],["No Google Play Store by default","Weak for school apps and notes"],"Media consumption only.","Real coursework and Google Classroom.","A couch tablet, not a study tablet — we say so plainly."),
  ],
  avoid="We don't recommend Fire tablets as a main study device, or any tablet with 32GB storage and no expansion. Budget for a case and pen before comparing headline prices.",
  faq=[("iPad or Android for students?","iPad for app quality and longevity; Android (Tab A11+/M11) for value, microSD and cheaper pens."),
       ("How much storage do I need?","128GB is the comfortable minimum for notes, PDFs and offline video."),
       ("Do I need a pen?","For handwritten notes and PDF annotation, yes — check whether it's bundled.")]),
 dict(slug="best-wireless-earbuds-under-50",cat="electronics",title="Best Wireless Earbuds Under $50 (2026)",
  desc="Soundcore, EarFun, CMF and JLab earbuds under $50 compared on ANC, battery, codecs and call quality — December 2026 prices.",
  intro="Budget earbuds in 2026 include active noise cancelling and hi-res codecs that used to cost triple. We compared manufacturer specs and December 2026 prices, and flag where sale prices do the heavy lifting. Research-based picks, no invented test scores.",
  picks=[
   P("Soundcore P31i by Anker","~$37–50 on sale","Adaptive ANC · up to 50h total · IP55",["Excellent all-round value on sale","Strong ANC for the class","Long total battery life"],["List price is above $50 — buy on sale","No wireless charging"],"Most people wanting one pair for everything.","Buyers who must have wireless charging.","Our top pick while sale pricing holds."),
   P("EarFun Air Pro 4i","~$40–53","Hybrid ANC · LDAC · wireless charging",["Most complete feature set here","Wireless charging case","Good app and multipoint"],["Price often sits just over $50","Fit depends on ear shape — try tips"],"Android users who want every feature.","Strict under-$50 budgets at list price.","The completeness champion; catch it on sale."),
   P("Soundcore P30i","~$30–50","ANC · 45h total · IP54",["Long battery with ANC","Proven, widely reviewed model","Comfortable everyday fit"],["Older than P31i","ANC a step below newer rivals"],"Battery-first buyers.","Call-heavy users in noisy streets.","Still a safe, long-lasting budget buy."),
   P("CMF Buds Pro 2 by Nothing","~$49","Hybrid ANC · LDAC · dial case",["Fun, useful case dial control","Good sound for the price","Distinctive design"],["Case dial is a gimmick for some","Availability varies by region"],"Design-conscious buyers.","Anyone wanting the longest battery.","Great value if you like the Nothing style."),
   P("JLab Go Pop ANC","~$26–36","Feed-forward ANC · compact case",["Cheapest credible ANC here","Tiny, pocketable case","Simple controls"],["Shorter battery than rivals","ANC is basic, not adaptive"],"Tight budgets and backup pairs.","Frequent flyers needing strong ANC.","ANC on a shoestring — expectations set accordingly."),
  ],
  avoid="We don't recommend no-name earbuds promising impossible battery life with no app, no warranty and no replacement tips. Also check whether a sub-$50 price is a temporary sale before comparing.",
  faq=[("Is ANC under $50 worth it?","Yes for buses, offices and study spaces — it won't match flagship models on planes, but it helps a lot."),
       ("LDAC vs AAC?","LDAC benefits Android users with hi-res sources; iPhone users get AAC regardless."),
       ("How long should battery last?","Look for 30+ hours total with the case; 40–50 hours is excellent at this price.")]),
]

NEWS = [
 dict(slug="redmi-pad-3-student-tablet-december-2026",title="Redmi Pad 3: a student-focused tablet with a 2.5K screen lands December 18",
  date="December 16, 2026",cat="electronics",
  body=["Redmi has confirmed its Pad 3 tablet goes on sale in China on December 18, with an 11-inch 2.5K display (276 PPI, up to 600 nits), an aluminium body and a battery advertised at 10,000mAh typical capacity. Redmi is marketing it directly to students, highlighting AI homework tutoring features.",
        "Pricing had not been announced at the time of reporting, and the chipset is unconfirmed — leaks point to a budget 6nm MediaTek chip similar to the previous model. Regulatory listings in several Asian markets suggest a wider release may follow.",
        "Our take: the screen and battery specs are exactly what students should want, but wait for confirmed pricing and update policy before choosing it over established budget tablets."],
  source=("Notebookcheck","https://www.notebookcheck.net/Upcoming-entry-level-tablet-launch-date-confirmed-with-10-000-mAh-battery-and-2-5K-display.1479268.0.html"),
  guide="best-budget-tablets-for-students"),
 dict(slug="nikon-z70-camera-december-2026",title="Nikon Z70 arrives with a 41MP sensor — what beginners should know",
  date="December 10, 2026",cat="camera-drones",
  body=["Nikon's Z70 mirrorless camera was among the notable early-December launches, built around a 41-megapixel back-illuminated CMOS sensor and the EXPEED 7 processor, aimed at photographers who want high resolution and fast shooting.",
        "That resolution is exciting for cropping and large prints, but it also means bigger files, faster cards and pricier lenses to do it justice. For a first camera, handling, autofocus and lens budget still matter more than megapixels.",
        "Our take: admire the Z70, then buy the beginner kit you can actually afford to complete — body, lens, card, battery and bag."],
  source=("CNBC TV18","https://www.cnbctv18.com/technology/tech-wrap-this-week-nikon-z70-camera-acer-googlebook-14-among-big-launches-20048931.htm"),
  guide="best-budget-mirrorless-cameras-beginners"),
 dict(slug="huawei-matepad-air-z-freebuds-7-december-2026",title="Huawei's December launch: MatePad Air Z tablet and FreeBuds 7 earbuds",
  date="December 16, 2026",cat="electronics",
  body=["At a global launch event in Istanbul on December 10, Huawei unveiled eight products, including the MatePad Air Z — a 12-inch tablet with a PaperMatte display and 144Hz refresh rate aimed at work and study — and the FreeBuds 7 open-fit earbuds with improved noise cancellation.",
        "PaperMatte screens reduce glare and feel closer to paper for reading and note-taking, which students will appreciate. As always with Huawei devices, check app availability and local warranty in your country before buying.",
        "Our take: interesting hardware, but budget buyers should compare total cost and app support against mainstream student tablets and earbuds first."],
  source=("Channel News Asia","https://www.channelnewsasia.com/media-release/huawei-unveils-dual-wide-foldable-smartphone-and-watch-air-global-launch-6710076"),
  guide="best-wireless-earbuds-under-50"),
 dict(slug="vivo-s70-big-battery-phone-december-2026",title="Vivo S70 series bets on huge batteries and a telephoto camera",
  date="December 14, 2026",cat="electronics",
  body=["Vivo's S70 series launched in China in mid-December, with the Flagship Edition confirmed to use a Snapdragon 8s Gen 4 chip, a very large battery (reported around 7,000–8,000mAh depending on variant) and a 64MP telephoto camera.",
        "Battery size has become the headline spec in mid-range phones, and for travel and long study days it genuinely matters. Camera quality, however, depends on processing as much as megapixels — wait for independent reviews.",
        "Our take: if battery life tops your list, this class of phone is worth watching as global pricing appears."],
  source=("GSMArena","https://www.gsmarena.com/vivo_s70_and_s70_flagship_edition_debut_with_8000mah_batteries-news-75911.php"),
  guide="best-budget-tablets-for-students"),
 dict(slug="ai-plus-pulsetab-india-december-2026",title="Ai+ PulseTab launches in India with an 8,000mAh battery",
  date="December 16, 2026",cat="electronics",
  body=["The Ai+ PulseTab launched in India alongside new Nova phones, with a 10.95-inch display, MediaTek Helio G88 chipset, 8,000mAh battery and a 13MP rear camera, going on sale the following month.",
        "Budget tablets live or die on software updates and after-sales support, not just battery size. New brands can offer great hardware value, but check update promises and service centres near you.",
        "Our take: a reminder that the budget tablet market keeps getting more competitive — compare support, not only specs."],
  source=("Gadgets 360","https://turbo.gadgets360.com/en/mobiles/ai-plus-pulsetab-price-in-india-launch-specifications-features-news-11333187"),
  guide="best-budget-tablets-for-students"),
]
