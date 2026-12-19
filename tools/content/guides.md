@@ store-speed-checklist | A practical website speed checklist | Website Speed Checklist for Owners | A simple website speed checklist: what to measure, how to fix images, apps, fonts and scripts, and when to ask a developer. | services: web-development,shopify-development,seo
Test your slowest important page on a phone, fix the main image first, remove apps you do not use and delay everything that is not needed on the first screen. Aim for the main content to appear within 2.5 seconds.
## What fast means in numbers
Google uses three measures called Core Web Vitals. These are the targets for a good score, based on 75% of real page visits:
| Measure | What it tells you | Good result |
| LCP | How quickly the main content appears | 2.5 seconds or less |
| INP | How quickly the page reacts to a tap | 200 milliseconds or less |
| CLS | How much the page jumps while loading | 0.1 or less |
You can read the details on [web.dev](https://web.dev/articles/vitals). Test your own site for free with [PageSpeed Insights](https://pagespeed.web.dev/).
## Step 1: choose the right page
Do not only test the homepage. Test the page your ads or search visitors land on most. For a store that is often a product or collection page. Write down the address, the date and the phone score before you change anything.
## Step 2: fix the main image
The big image at the top is often the slowest part of the page.
- Export it at the size it is shown, not the size from the camera
- Use WebP or AVIF
- Do not lazy load the first image
- Do lazy load images further down
- Set the width and height so the page does not jump
## Step 3: question every app and script
Open your list of apps or plugins. For each one ask: does this bring in money or save time? If nobody knows what it does, test the site without it. After you remove an app, check that its code is gone from the theme too.
## Step 4: calm down the fonts
Two font families are enough for most brands. Each extra weight is another file. Load only the weights you use.
## Step 5: delay what can wait
Chat bubbles, review widgets, videos and popups rarely need to load first. Show a still image for a video and load the player when someone taps it.
## Step 6: test what you changed
Make one change at a time and test the menu, the forms, the cart and the checkout. A fast page with a broken button is worse than a slow one.
## Real example
Our redesign for Inner Light Sauna raised its speed score from 62 to 86. The conversion rate was also 12% higher after 2 weeks. The redesign changed more than speed, so I would not give speed all the credit.
## When to call a developer
Ask for help if the slow part comes from the theme, the server or code you cannot remove safely. Send your test results with the message, because it saves time.
? What is a good PageSpeed score? | Use the score as a guide, not a goal. A page that passes the three Core Web Vitals for real visitors is in good shape, even if the lab score is below 100.
? Why does my score change every time I test? | Lab tests depend on the network, the server and third party scripts at that moment. Run the test three times and compare the middle result.
? Does speed affect SEO? | It is one of many signals. Helpful content matters more, but a slow page loses visitors before they read it.
? Will removing apps break my store? | It can. Test in a copy of your theme first and check the product page, cart and checkout afterwards.

@@ mobile-store-review | Review your website on mobile | Mobile Website Review Checklist | Check your website on a real phone in 20 minutes with this mobile review checklist for menus, product pages, forms and checkout. | services: ui-ux-design,web-design,conversion-rate-optimisation
Open your site on a real phone, use one hand and try to finish the main task: buy, book or send a message. Write down every moment you stop, zoom, wait or guess. Fix those moments first.
## Before you start
You need a phone, mobile data instead of office wifi, and a private browser window so you see what a new visitor sees. Set a timer for 20 minutes. If you can, ask someone outside your company to do it while you watch.
## Part 1: the first screen
- Can I say what this business sells?
- Is the main button visible without scrolling?
- Does a popup or cookie banner cover the page?
- Is the text readable without zooming?
A big headline is only useful if it says something clear.
## Part 2: the menu
Open it, go one level down, come back and close it. Check that the page scrolls normally afterwards. Read every label and ask if a new customer would understand it.
## Part 3: a product or service page
1. Is the price visible near the name?
2. Can I see the options, such as size or color, clearly?
3. Do the photos open and close properly?
4. Are delivery and returns easy to find?
5. Can I reach the button with my thumb?
## Part 4: forms
Fill in the form with a long name and a wrong email address. Read the error message. Does it say what to fix? Is the right keyboard shown for email and phone number? Can you still see the button when the keyboard is open?
## Part 5: cart and checkout
Add a product, change the quantity, remove it and add it again. Look for costs that appear late. Go as far as the payment step.
## How to sort what you found
| Problem | Example | When to fix |
| Stops the task | The form does not send | Today |
| Slows people down | The size guide opens in a new page | This week |
| Looks untidy | Uneven spacing | When you have time |
## Common things I find
- Buttons too close together
- Text inside images that cannot be read on a phone
- A chat bubble on top of the buying button
- Filters that open but do not close
- A sticky header that takes a quarter of the screen
## Why a real phone matters
The phone view in a desktop browser is helpful for layout. It does not show you the keyboard, slow data, sunlight or your thumb. Use both, and trust the real phone.
? How often should I review my site on mobile? | Once a quarter, and after every change to the theme, menu, checkout or apps.
? Which phones should I test on? | One iPhone and one Android phone cover most visitors. Check your analytics to see which screen sizes your customers use.
? Is a responsive website enough? | Responsive means the layout fits. It does not mean the task is easy. That is why you need to try it yourself.
? Should mobile and desktop show the same content? | Yes, the important content should be the same. The order and layout can change.

@@ personalised-product-flow | Designing a personalized product flow | Personalized Product Flow: Design Guide | How to design a personalized product flow: inputs, previews, limits, cart and order data, with a test list for awkward customer inputs. | services: custom-functionality,shopify-development,ui-ux-design
Work backwards from the finished product. List what production needs, turn each item into one clear question, show limits before people type and check that every answer reaches the order.
## Step 1: start with the final order
Ask the person who makes the product: what do you need to know? It may be the text, the font, the color, the position, a photo and a deadline. If a detail is missing on that list, it will be missing in the order.
## Step 2: turn each detail into a question
Use the customer’s words. Name on the mug is better than custom text field 1. Ask one thing at a time and keep the order logical: choose the product, choose the design, add the text, check it.
## Step 3: show limits early
| Limit | Where to show it |
| Number of characters | Next to the field, with a counter |
| Letters or symbols that do not print | Under the field, before typing |
| Photo size or type | Beside the upload button |
| Extra production time | Near the price and again in the cart |
An error after the customer has finished feels like a trap. The same note before they start feels like help.
## Step 4: decide how exact the preview is
A rough preview helps people imagine the product. An exact preview is a promise. Tell people which one they are looking at. If the final font or color can look different, say so beside the preview.
## Step 5: let people change their mind
Keep their choices when they go back. Let them edit from the cart. Nobody should type a long message twice.
## Step 6: follow the data
Place a test order and compare what you typed with:
1. The cart
2. The checkout
3. The order in your admin
4. The confirmation email
5. The sheet or file your production team uses
If any of them cuts the text, change it before you launch.
## Test these awkward inputs
- A very long name
- Accents, such as José or Zoë
- An emoji
- An empty field
- Extra spaces at the end
- Two personalized items in one cart
- A photo taken sideways
## Returns and approval
Personalized items often cannot be resold. Say clearly what your policy is before the customer pays, and check the rules in the countries you sell to. For expensive items, a proof that the customer approves can prevent arguments.
? Do I need an app for personalized products on Shopify? | Simple text and options usually work with an app. A custom build makes sense when the preview, the rules or the order data are too specific for an app.
? Is a live preview necessary? | No. For a short engraving, a clear example photo may be enough. A preview helps most when position, size or photos are involved.
? How do I reduce mistakes in names? | Show the text again in large letters before the cart and ask the customer to check the spelling.
? Where should the personalization price appear? | Next to the option that adds it, and again in the cart. Hidden extras are a common reason to leave.

@@ shopify-redesign-checklist | A practical Shopify redesign checklist | Shopify Redesign Checklist | A Shopify redesign checklist for planning, design, SEO and launch, so you improve the store without losing the sales you already have. | services: shopify-redesign,shopify-seo,conversion-rate-optimisation
Write down why you are redesigning, save your current numbers, protect the pages and URLs that already sell, test with real products and compare the same numbers after launch.
## Step 1: name the reason
We need a fresh look is not a reason. Try to finish this sentence: customers cannot ____ because ____. For example, customers cannot compare sizes because the size guide is on another page. One clear problem keeps the whole project focused.
## Step 2: save your starting numbers
Before anyone opens a design tool, write down:
- Conversion rate on mobile and desktop
- Average order value
- Your ten best pages by sales and by search traffic
- Speed test results for three key pages
- The questions customers ask support most often
Without these you will never know if the redesign helped.
## Step 3: decide what must stay
Some old pages look plain and sell very well. Mark them. Keep their main message, photos and structure, and only improve what is in the way.
## Step 4: review the full journey
Go from the ad or search result to the collection, the product, the cart and the checkout. A beautiful homepage cannot repair a confusing product page.
## Step 5: design with real products
Use your longest product title, the item with the most variants and the product with only one photo. If the layout survives those, it will survive the rest.
## Step 6: protect your SEO
- Keep URLs the same where you can
- Make a list of any URL that must change
- Set up a redirect for each one
- Keep useful text on collections and products
- Check titles and descriptions after the theme changes
Google says to keep redirects as long as possible, generally at least one year.
## Step 7: test before launch
1. Buy a product on a phone
2. Use a discount code
3. Send every form
4. Try the search with a typing mistake
5. Check the menu, filters and back button
6. Make sure tracking counts one purchase once
## Step 8: launch at a calm time
Avoid the week of a big sale. Keep the old theme saved so you can switch back. Place a real order right after launch.
## Step 9: compare fairly
Look at the same numbers after a few weeks. Note sales, seasons and ad changes in that period. Then choose the next improvement.
## What a focused redesign can do
Four stores we redesigned saw a higher conversion rate: [SparkX eBikes](/projects/sparkx-ebikes/) 34% after 4 weeks, [NIVIRU Perfumes](/projects/niviru-perfumes/) 32% after 2 months, [Yatkovski Jewelry](/projects/yatkovski-jewelry/) 27% after 1 month and [OQBA Perfumes](/projects/oqba-perfumes/) 25% after 3 weeks. Every store is different, so your results may vary.
? How often should I redesign my Shopify store? | When customers struggle or the store no longer fits your products. Small improvements every few months are often better than a big redesign every few years.
? Will a redesign hurt my SEO? | It can if URLs change without redirects or useful text disappears. Keep both and the risk is much lower.
? Should I buy a new theme or change the current one? | If your theme is supported and the structure is sound, improving it is often enough. A new theme makes sense when the old one blocks what you need.
? Can I redesign only the product page? | Yes. If most of your visitors land there, it is often the best place to start.

@@ website-cost | How much does a website cost? | How Much Does a Website Cost? | See what decides the cost of a website, my Shopify redesign prices from $450, the yearly costs to expect and how to compare quotes. | services: web-development,shopify-development,web-design
My Shopify redesign packages cost $450, $650 or from $1,200 USD. Other websites are priced by scope: the number of page types, the features, the content and the platform fees. Ask for a written scope before you compare quotes.
## My Shopify redesign prices
| Package | Price | What you get |
| Store Fix | $450 USD | Mobile speed and layout fixes, a better product page, clear trust, shipping and returns information |
| Conversion Rebuild | $650 USD | Store Fix plus a new homepage, collection, product page and cart, and an app clean up |
| Growth Funnel | From $1,200 USD | Conversion Rebuild plus an ad landing page, upsells, abandoned cart emails and ad graphics |
My team at Xylo Solutions delivers these packages. Very large catalogs and custom features are quoted separately. You can see who each one suits on the [Shopify redesign page](/services/shopify-redesign/#prices).
## The seven things that decide the price
| What | Costs less | Costs more |
| Page types | A few shared layouts | Many unique layouts |
| Design | A theme in your brand style | A custom design |
| Features | Contact form, blog | Booking, members, calculators |
| Content | Text and photos are ready | Writing and photos are needed |
| Products | A small, clean catalog | Many variants or messy data |
| Integrations | None or one standard tool | Several systems that must talk |
| Moving | A new site | Old URLs, orders and customers to move |
Page types matter more than pages. Fifty blog posts use one layout. Five very different pages need five.
## Costs people forget
A website also has running costs. Ask about each of them before you sign:
- Domain name, paid every year
- Hosting, or a platform plan such as Shopify
- Premium theme, apps or plugins
- Payment fees on each sale
- Email tools
- Updates, backups and small changes
Platform prices change and can differ by country, so check the [Shopify pricing page](https://www.shopify.com/pricing) or your hosting company for today’s price.
## Why quotes for the same site look so different
One person quotes the design only. Another includes the build, the content, testing and a month of support. The second number looks bigger and may be the better deal. Ask every supplier the same six questions:
1. Which pages and features are included?
2. Is the content included?
3. How many review rounds do I get?
4. What will I pay each month after launch?
5. Who owns the website, domain and accounts?
6. What happens if something breaks after launch?
## How to spend less without a bad result
- Start with the pages that bring money
- Prepare text and photos before the build
- Use a good theme and change only what matters
- Choose one person to give feedback
- Leave nice extras for phase two
## When a cheap website becomes expensive
A low price is fine when the scope is small and clear. It becomes expensive when the site cannot be edited, the code cannot be handed over or the mobile version was skipped. Then you pay twice.
## How I price a project
I start with a free 15 minute audit call. If you want my help, I send a scope and a price that shows each part separately. Platform fees and ad spend are never hidden inside my fee, and paid work starts only after you agree.
? How much does a Shopify redesign cost? | My packages are $450 for a Store Fix, $650 for a Conversion Rebuild and from $1,200 USD for a Growth Funnel. The price is agreed in writing before work starts.
? Is a Shopify store cheaper than a custom website? | Often yes for selling products, because hosting and checkout are part of the platform. Custom websites make sense when you need features a platform does not offer.
? Do I have to pay everything at once? | Payment terms differ. I put the price and schedule in writing before work starts. Larger projects can be split into phases.
? How much does a website cost per month? | Add your domain, hosting or platform plan, apps and support. Ask for this number in writing, because it continues after the build is paid.
? Can I get an exact price on the first call? | For a Shopify redesign package, the prices are on this page. For other projects I need the page list, features and content first. Then you get a written scope and price.

@@ website-timeline | How long does it take to build a website? | How Long Does a Website Take to Build? | How long a website takes: 1 to 4 weeks for my Shopify redesign packages, the stages from plan to launch and how to avoid delays. | services: web-development,shopify-migration,shopify-redesign
My Shopify redesigns take about 1 week for a small job and 2 to 4 weeks for a bigger one. Other websites depend on the scope, the content and how fast decisions are made. Waiting for text, photos and feedback is often slower than the build.
## My Shopify redesign timelines
| Package | What changes | Typical time |
| Store Fix | Mobile layout, product page, trust and shipping information | About 1 week |
| Conversion Rebuild | Homepage, collection, product page and cart | 2 to 3 weeks |
| Growth Funnel | All of that plus an ad landing page and offers after purchase | About 4 weeks |
If you sell many products or need something custom, it takes longer. I put the dates in writing before I start. Prices are in my [website cost guide](/guides/website-cost/).
## The stages of a website project
| Stage | What happens | What you do |
| Plan | Goals, page list, features, price | Answer questions, agree the scope |
| Content | Text, photos, product data | Send it in one place |
| Design | Key pages first, then the rest | Give clear feedback |
| Build | Pages, features, integrations | Review working links |
| Test | Phones, forms, speed, orders | Try it like a customer |
| Launch | Domain, redirects, tracking | Say yes and be available |
Some stages can overlap. Content and design, for example, work best side by side.
## What makes a project faster
- One person who can decide
- Content that is ready before design starts
- A short list of must have features
- Feedback in one message, not in ten
- Access to the domain, store and tools on day one
## What makes a project slower
- New features added in the middle
- Photos that arrive at the end
- Five people with five opinions
- Product data with missing sizes or prices
- A migration with old URLs nobody has listed
## Small job or big job?
A landing page has one goal and a few sections. A store has products, payments, delivery rules and emails. A migration has all of that plus old data. This is why an honest developer asks questions before giving you a date.
## How to plan around a launch date
1. Write the date you really need, not the date you hope for
2. Put the last week aside for testing
3. Decide what can wait until after launch
4. Avoid launching on the day of a big sale
5. Tell your team when their feedback is due
If the date cannot move, make the scope smaller. Cutting the testing is the worst way to save time.
## After launch
A new website is not finished on launch day. Search engines need time to visit it. If you moved from an old address, Google says a small or medium site can take [a few weeks](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) for most pages to be processed. Use that time to check forms, orders and search data.
## How I set a schedule
After the free audit call I review your scope, content and access. Then you get a schedule with review points, including the days when I need something from you.
? How long does a Shopify redesign take? | About 1 week for a Store Fix, 2 to 3 weeks for a Conversion Rebuild and about 4 weeks for a Growth Funnel. Slow feedback and missing content add time.
? Can a website be built in a week? | A small landing page with ready content can move quickly. A full store with many products, integrations or a migration needs more time to build and test properly.
? What should I prepare before I hire a developer? | Your goal, a page list, text, photos, logo files, access to your domain and two or three websites you like.
? Why do website projects run late? | Most often because content or decisions arrive late, or because the scope grows. A clear plan on both sides prevents most of it.
? Will my current website stay online during the work? | It should. A new version is built separately and replaces the old one at launch.

@@ shopify-vs-woocommerce | Shopify or WooCommerce: which one is right for you? | Shopify vs WooCommerce: How to Choose | Shopify vs WooCommerce in simple words: cost, control, SEO, upkeep and who each one suits, from a developer who builds online stores. | services: shopify-development,shopify-migration,custom-development
Choose Shopify if you want to sell products and let someone else handle hosting, security and checkout. Choose WooCommerce if you already use WordPress, need deep control and have someone to look after the site.
## The short comparison
| | Shopify | WooCommerce |
| What it is | A hosted store platform | A plugin for WordPress |
| Hosting | Included in the plan | You choose and pay for it |
| Updates and security | Mostly handled for you | Your job, or your developer’s |
| Monthly cost | Plan plus any paid apps | Hosting plus any paid plugins |
| Design freedom | High, inside the theme system | Very high, with full code access |
| Checkout | Ready to use, limits depend on the plan | Flexible, needs more care |
| Content and blog | Good for most stores | Very strong, it is WordPress |
| Best for | Teams who want to focus on selling | Teams who want control |
## Cost: look at the full year
The WooCommerce plugin is free to install. The store around it is not. You need hosting, a domain, backups and often paid plugins. Shopify has a monthly plan that includes hosting, and apps can add to it. Add up twelve months of each, with the tools you really need. Check current prices on the [Shopify pricing page](https://www.shopify.com/pricing) and with your hosting company.
## Upkeep: who fixes it on a Sunday?
With Shopify, the platform takes care of servers and core updates. With WooCommerce, updates to WordPress, the theme and the plugins can affect each other. That is manageable with a good developer. It is stressful without one.
## SEO: both can rank
No platform wins a ranking by itself. Useful pages, clear structure, speed and links matter more. WooCommerce gives you more control over URLs. Shopify has a fixed structure for products and collections, which is fine for most stores.
## Custom features
Both can be extended. Shopify uses apps and theme code. WooCommerce lets you change almost everything. If your idea is unusual, write down exactly what it has to do before you choose. Sometimes a standard app already does it.
## Five questions that decide it
1. Who will look after the site after launch?
2. Do you sell products, or is content the main thing?
3. Do you need something a normal store cannot do?
4. Do you already have a WordPress site that works well?
5. What will the first full year cost on each side?
If nobody on your team wants to think about updates, Shopify is usually the calmer choice.
## Thinking about moving?
Do not move only because another platform is popular. Move when the current one costs you sales or too much time. My [WooCommerce to Shopify SEO migration guide](/guides/woocommerce-shopify-seo-migration/) shows how to protect your search traffic.
## My view
I work with Shopify often, so I know its strengths best. I still recommend WordPress when content leads the business or when a good WooCommerce store only needs repairs. The right platform is the one your team can run.
? Is Shopify better than WooCommerce for beginners? | For most beginners, yes. Hosting, security and checkout are ready, so you can focus on products.
? Is WooCommerce really free? | The plugin is. Hosting, a domain and some extensions usually cost money, and so does your time.
? Can I move from WooCommerce to Shopify later? | Yes. Products, customers and orders can be moved, but some features need a replacement and URLs need redirects.
? Which one is better for SEO? | Both can do well. Content, structure, speed and links decide far more than the platform.
