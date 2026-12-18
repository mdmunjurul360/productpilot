# Amazon Associates Signup Checklist — for Munjurul (morning, together)

তৈরি: 17 December 2026. Account Munjurul নিজে খুলবে, Maya পাশে থেকে guide করবে। কোনো personal/tax/payment তথ্য chat-এ দেওয়া যাবে না — সব Amazon-এর নিজের form-এ নিজে type করবে।

## আগে যা ready রাখবে
- Website: **https://getproductpilot.site** (live, 6টা guide + tech news + disclosure/privacy page আছে)
- Amazon account (নিজের নামে, নিজের email — job email munjurul631@gmail.com ব্যবহার করা যায়)
- নিজের আসল নাম, ঠিকানা (Bangladesh), phone number
- Payment method সিদ্ধান্ত (নিচে দেখো)
- Tax তথ্য: Bangladesh থেকে সাধারণত W-8BEN form online-এ পূরণ করতে হয় (US person না হলে)। TIN/জাতীয় পরিচয় সংক্রান্ত যা চায়, নিজে বসাবে।

## Exact steps
1. যাও: **affiliate-program.amazon.com** → "Sign up" (Amazon.com / US program — আমাদের site English, US buyer target)।
2. নিজের Amazon account দিয়ে login / নতুন account খোলো।
3. Account information: payee name = নিজের আসল নাম (MD Munjurul Islam), address = Bangladesh-এর আসল ঠিকানা, phone verify করো।
4. Website list-এ যোগ করো: `https://getproductpilot.site` — শুধু এই একটা site দিলেই হবে। Social account থাকলে পরে যোগ করা যায়।
5. Profile: site কী নিয়ে (kitchen, camera, electronics buying guides + tech news), traffic কোথা থেকে আসবে (search, Pinterest, YouTube) — সত্যি করে লিখবে, বাড়িয়ে না।
6. Store ID / tracking ID বেছে নাও — যেমন `productpilot-20` জাতীয় কিছু (available থাকলে)। এই ID-টাই Maya-কে দেবে (এটা public identifier, secret না)।
7. Phone verification (PIN call/SMS) শেষ করো।
8. Tax interview: "non-US person" হিসেবে W-8BEN online form পূরণ করো। নিজের তথ্য নিজে দেবে; Maya শুধু কোন ঘরে কী বসে বুঝিয়ে দেবে।
9. Payment method বেছে নাও (নিচে)।
10. Submit করে confirmation email-এর জন্য অপেক্ষা করো।

## Bangladesh থেকে payment — verify করতে হবে
- **Direct deposit (US bank account):** Bangladesh-এর সাধারণ bank account-এ সরাসরি হয় না; সাধারণত US routing number লাগে।
- **Amazon gift card:** সহজ, কিন্তু টাকা Amazon-এই খরচ করতে হয় — আসল income হিসেবে দুর্বল।
- **Check (cheque):** Bangladesh-এ পৌঁছাতে দেরি, bank-এ ভাঙানো কঠিন/খরচ বেশি হতে পারে।
- **Payoneer / Wise-type US receiving account:** অনেক Bangladeshi affiliate এভাবে নেয় — কিন্তু Munjurul-এর Payoneer পুরনো account মায়ের নামে, recovery বাকি। নতুন/নিজের নামে account খোলা যায় কিনা, Amazon-এর current policy অনুযায়ী signup-এর সময় verify করতে হবে। কারো নামের account ব্যবহার করা যাবে না — payee নামের সাথে মিল থাকতে হয়।
- সিদ্ধান্ত signup-এর দিনই নেওয়া যাবে; payment method পরে বদলানোও যায়। প্রথম commission আসতে সময় লাগবে, তাই তাড়াহুড়ো নেই।

## সবচেয়ে গুরুত্বপূর্ণ নিয়ম: 180 দিন / 3টা sale
- Account খোলার পর **180 দিনের মধ্যে অন্তত 3টা qualifying sale** (নিজের কেনা নয়, আসল buyer-এর কেনা) না হলে Amazon application reject করে account বন্ধ করে দিতে পারে।
- তাই কৌশল: account খোলার আগেই site-এ guide ready (হয়ে গেছে ✓), খোলার পরপরই Pinterest/YouTube/social-এ guide share করে traffic আনা শুরু করতে হবে।
- নিজে নিজের link থেকে কেনা, বন্ধুকে দিয়ে কিনিয়ে দেওয়া — এগুলো policy violation, account ban হতে পারে। কখনো না।
- দাম site-এ লিখলে "price checked" তারিখসহ (আমরা করেছি ✓); Amazon-এর ছবি/দাম API ছাড়া copy করা যাবে না।
- Disclosure প্রতিটা guide-এর উপরে আছে ✓ ("As an Amazon Associate, ProductPilot earns from qualifying purchases" — approval-এর পর এই line-টা disclosure page-এ final করা হবে)।

## Tracking ID পেলে যা হবে (Maya করবে)
1. ID-টা বসবে একটাই জায়গায়: `~/workspace/productpilot-affiliate/site-src/content.py` → `AFFILIATE_TAGS = {"amazon": "তোমার-ID", ...}`
2. `python3 build.py` চালিয়ে rebuild + Vercel deploy — সব Amazon button-এ auto tag যোগ হয়ে যাবে।
3. Live site-এ button link যাচাই করে তোমাকে দেখানো হবে।
4. একইভাবে পরে eBay Partner Network / AliExpress / Daraz affiliate ID যোগ করা যাবে।

## যা কখনো করা যাবে না
- Password, tax ID, bank তথ্য chat-এ পাঠানো।
- অন্যের নামে account বা payment method।
- নিজের link থেকে নিজে কেনা।
- "Lab tested" জাতীয় ভুয়া দাবি (site থেকে সরানো হয়েছে ✓)।
