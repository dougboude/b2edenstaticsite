# Back to Eden company website launch brief

**Working plan for Doug and Jen.** The current local prototype structure and preview instructions appear under “Approved local prototype.” Earlier discovery and launch proposals remain for reference.

## Agreed direction

- Introduce Back to Eden Natural Health and Wellness as a whole, including the people behind the farmers market business and its first storefront in Nevada, Missouri.
- Launch a static site in this folder. Online sales belong to a later phase.
- Judge proposed content by whether it helps a visitor know Doug and Jen, feel comfortable approaching them, learn something reliable, or discover something useful.
- Wally coordinates. Lisa's canonical Marketing Director role guides audience, positioning, and structure; the named agent was unavailable during initial discovery. Use Pax or Rosemary when a specific research or herbal question warrants it.
- Review the working mission with the founders. Review a reasoned sitemap and annotated homepage outline before drafting full copy or designing screens. Obtain plan approval before generating code. Doug or Jen reviews public content and material health claims.
- Review the actual site locally on desktop and mobile in increments. Hosted deployment, publishing, repository auto-deploy, and changes to DNS or existing services each require explicit authorization.

## Comparable shops and ideas to discuss

The shortlist used physical storefronts with at least 100 reviews and a rating of 4.5/5 or higher on a third-party listing. The ratings guided selection; they do not measure the websites' performance.

| Reference | Feature to examine | Question for Back to Eden |
| --- | --- | --- |
| [Rebecca’s Herbal Apothecary](https://www.rebeccasherbs.com/) | The shop story describes being inside. The visit page gives parking details. Classes have their own invitation. | What would make a first visit feel familiar before someone arrives? |
| [Cambridge Naturals](https://www.cambridgenaturals.com/) | Visitors can find hours, events, and pickup or delivery from the homepage. | Which action matters most for a local visitor? What can a distant visitor do? |
| [Cheryl’s Herbs](https://cherylsherbs.com/) | Product categories use short explanations. Individual plant articles identify their authors. | Which shelf or preparation needs an explanation for a newcomer? |
| [Rosemary’s Garden](https://www.rosemarysgarden.com/) | Collections distinguish ready-made goods from supplies. Store details explain pickup and shipping. | Where would a picture of making something teach more than a product list? |
| [Herbiary](https://www.herbiary.com/) | Its interim site explains exactly where to find the shop inside a public market. | What photo or landmark would help someone find our door? |

## Founder discovery

**Working mission confirmed by Doug, speaking for both founders.** Doug and Jen want to share what they have learned about natural health with anyone who wants to learn. They want people to feel comfortable asking an honest question, to be heard without judgment, and to discover practical options they can weigh for themselves. Their values include trust, generosity, and respect for each person's choice. This is internal planning language. Public wording still needs founder review.

**How the shop began.** Doug described about sixteen years of learning together through gardening, gathering herbs, preparing tinctures, and fermenting foods and drinks. After moving to Nevada, Jen began baking sourdough. People came back for her baking, and the market table became a place to talk and learn. After roughly three years at the market, the founders wanted more than three hours each Saturday to serve neighbors and build a livelihood. They experienced the opportunity to open the shop as God's provision. Doug reported on December 22, 2026 that the storefront had begun its fourth week open for retail. Verify hours before publication.

**Website implication.** A newcomer should be able to recognize the founders, see what they can learn, and feel welcome to start a conversation even before choosing a product. Use founder experiences to convey this. Keep the customer example that informed this discussion private.

**What Doug hopes visitors tell a friend.** The shop has a surprising breadth of health and wellness offerings. Doug and Jen are kind, knowledgeable, easy to talk with, and sincerely interested in helping. Doug hopes people leave having learned something new through a meaningful conversation. This is a desired impression, not a customer testimonial or inventory promise. When evaluating the references, look for ways to show both the range of the shop and what a visitor might learn in conversation.

**Homepage welcome: founder direction confirmed.** Doug wants visitors to encounter the founders' Christian belief directly from the beginning. In the opening welcome, explain that their approach to health begins with acknowledging God as Creator of each person, including the body. Doug and Jen describe caring for the body as stewardship. Their conversations and shop signs give this belief context. Exact public wording awaits founder review.

**Founder-selected signage reference.** Asked which sign best expresses the tone he wants visitors to encounter, Doug chose the one above the natural remedies section. He gave its wording as “Natural remedies, exploring the gifts of God's creation.” The invitation to explore and explicit mention of God are both significant. Candidate asset: a real photo showing the sign above the shelves. Check lettering, punctuation, and line breaks against the sign before reproducing it. Its use and placement on the site are still proposals.

## Doug's reactions to the reference sites

- **Cambridge Naturals:** Carry forward the opening view inside the real shop. Doug felt almost as if he were there and wanted to walk in. Pair that kind of image with the founders' direct welcome. He found Cambridge's focus hard to discern across its story, blog, and classes. Each Back to Eden section should visibly serve the same mission.
- **Rebecca's navigation:** Doug likes Herbs & Teas, Supplies, Gifts, Education, and About. Body and its subcategories merit a closer look against the actual assortment. Omit Aromatherapy and Essences. These are navigation candidates, pending review of Back to Eden's own offerings, including foods and ferments.
- **Established date:** Doug likes the cue to the shop's history. Verify the year and whether it refers to the start of the business at the market or to the storefront before displaying it.
- **Education:** A substantial, coherent education section is a primary goal. Give it a clear place in navigation. Agree on audiences, learning topics, formats, existing approved material, and the depth required at launch.
- **Launch membership:** Doug wants a personal invitation to join the Back to Eden community. Build and operate the sign-up form, server-side handling, and member list ourselves. Render is the preferred host. The public pages stay static; membership enrollment is the launch feature that needs a backend. Review the existing apps for reusable patterns before proposing the implementation. Require first name and email. Members need no login at launch. Define the email opt-in and unsubscribe flow. Those emails could carry education, early product news, and offers alongside Facebook. Keep core education public.

**Member experience confirmed:** Joining and receiving communications is sufficient at launch. Members need no login for this experience.

**Private founder admin at launch:** Doug and Jen need authenticated access to prepare and explicitly send updates to subscribed members. Doug selected a simple composer: type or paste text, upload photos, and arrange them in the desired order. On desktop, a live preview on the right shows the message as an email and updates when text or photo order changes. Proposed for narrow screens: an accessible Preview toggle. The delivered email should preserve paragraph breaks and the chosen photo order. Include a test send, unsubscribe handling, and protection against accidental duplicate sends in the proposed workflow.

**Traffic reporting at launch:** Show visitation over a selected period, including estimated unique visitors. Proposed companion measures: page views, most-read pages, and confirmed signups. Render's [logging documentation](https://render.com/docs/logging) says Static Sites do not emit request logs. Collect page views via a first-party endpoint if using Render Static Sites; define the visitor estimate, privacy approach, and retention before implementation. Keep traffic reporting separate from membership identities.

**Reuse an update in the education library:** Doug confirmed that a founder can publish a member update as a public library article from the same draft. Reuse its text, photos, and photo order. Sending an email and publishing an article each require a deliberate founder action. Support either destination or both; a later edit to a published article must not resend the email.

**First library article candidate:** “What is fire cider, and how do people use it?” Doug says purpose and use come up often at the counter. Gather the founders' own explanation before drafting. Verify any material health claims and obtain founder review before publication.

**Facebook alongside the website:** Keep the existing Facebook Page active for education, local discovery, and eventual store marketing. Doug confirmed manual reuse works at launch: he can copy text from a Facebook post into the website editor and upload the same photos. No Facebook-specific editor control or cross-posting integration is required. Revisit automation if the workload grows. The website editor still supports emailing members and publishing to the library from one draft.

### Future capabilities to keep in mind

- **Site-wide chat:** Deferred to a separate effort. The only launch consideration is layout: allow a future chat entry point to fit without obscuring text, navigation, or the community invitation on mobile or desktop. No visible placeholder or launch integration. Revisit private visitor conversations, Slack replies, and optional AI assistance when planning that effort.

- **Customer accounts:** Doug envisions accounts for reservations, class registrations, and eventually shopping. Additional member resources are a possibility. Decide on sign-in and member benefits when those capabilities are planned.
- **Massage chair:** Plan for dated time slots for one chair. A booked slot must be unavailable to other customers. Decide when online scheduling is needed and how staff will enter walk-in or phone reservations in the same schedule.
- **Classes:** Support registration up to each class's seat limit and give Doug and Jen a reliable headcount for preparation. Some classes will require a materials fee. Decide when and how payment confirms a place. Class payments may be needed before the retail online store.
- **Launch boundary confirmed by Doug:** Build the public information site first. Chair booking, class registration, materials-fee collection, and online shopping are future work. Choose booking and payment services when those projects begin.
- **Possible welcome offer:** Doug suggested 10% off a new member's first store visit if they do not already qualify for a discount. He confirmed existing 10% discounts for veterans, first responders, and seniors. Confirm eligibility, redemption at the counter, and final offer wording with the founders before advertising the new incentive.

**Sourdough and contact:** Explain that Back to Eden carries sourdough baked goods and the selection varies. Show representative photos if approved. Doug does not want a daily bakery menu or a commitment to keep online stock current. Offer a visit or a tap-to-call link to the public Google Voice shop number for today's selection. Include the official customer email for general inquiries. Verify public contact details against Business Quick Info before implementation. The placement of sourdough in the navigation is still open.

**Doug's walk-through of the open shop.** Use these founder-reported details to select representative scenes and explain what visitors can do. Assortments change; shelf counts are unnecessary for launch.

- Loose-leaf teas, powdered green matcha, infusers, cups, and pots. Doug often shows visitors how to use loose-leaf tea. Nearby, visitors dispense locally roasted coffee beans and can grind them in the shop. The section also carries a mushroom-based coffee powder.
- Bulk herb rack with preparations in progress: a gallon jar of fire cider, fermented garlic, and an aging tincture. The natural remedies shelves include house-made and sourced tinctures, salves, supplements, and tea blends developed by Doug and Jen. The large wooden bowl on display is the one they use for blending tea.
- Cooler with fermented beverages, microgreens, miso, and green juice. Sourdough at the counter, bulk wheat berries visitors dispense themselves, and a grain mill. Tools include sourdough accessories, fermentation kits, Mason jar attachments, and masticating juicers.
- Body and home items include shampoo bars, shower steamers, essential oils, and diffusers. Carrying these products is distinct from offering a dedicated aromatherapy or essences section.
- Books on natural health, mostly for purchase with some for reference, and a small pew to sit on. Doug's seed-grown Madagascar palms start conversations. Antique apothecary bottles, tins, a brass mortar and pestle, and signage give the store a recognizable character.

**Herb rack at launch:** Doug most often sees visitors linger at the rack, reading the large-print labels that explain traditional uses. Show the rack and use a real photo close enough for visitors to read a few jars and see the kind of information offered. Check legibility on a phone during local review and have a founder review the visible label wording. Save browsing individual herbs and their labels for the future online store, where each label can accompany its herb.

**Distant visitors and business growth:** The long-term business objective is to reach customers beyond Nevada who buy, reorder, and can eventually subscribe to regular product deliveries. Doug used Lights Out herbal tea as an example of a blend someone might want replenished. Quantity and frequency were illustrative. Reordering and recurring paid purchases belong to future commerce and are distinct from free community membership. At launch, introduce the founders, their work, and recognizable offerings so visitors can remember a product by name, learn more, and stay connected.

**Reasons to return before online sales:** Share new educational pieces, tea blends, herbs, shop sections, and eventually classes as they become available. Bulk spices have arrived, but Doug still needs to build the rotating display. Confirm the display is open to shoppers before listing bulk spices as available in store.

**Products to feature up front:** Doug wants fire cider, Back to Eden’s own herbal tea blends, and colloidal silver visible early on the homepage. These are the likely first online sales categories. Fire cider has a particular place in the founders’ ambitions: Doug wants people far beyond Nevada to seek out Back to Eden by name for it. Doug reported 21 ingredients in the previous formulation and 22 in the latest batch with the addition of thyme. Treat the count as batch-specific until the founders confirm what applies to the product being featured. The homepage can introduce these products at launch; ordering and recurring deliveries follow in the commerce phase.

**Updated shop direction for founder review.** Expand the original three-product feature to five prominent destinations: epigenetic activators, fire cider, colloidal silver, house herbal tea blends, and probiotics. This expands the earlier three-feature layout wherever it appears in the prototype notes and photo checklist. Proposed homepage treatment: a compact, visible set of five named photo links, followed by the herb-rack glimpse and a link to the complete shop guide.

**Proposed shop guide.** Give each featured family a stable page. Also provide pages for the Herb Rack, Tea Nook, Coffee, Whole Grains & Fresh Flour, and the other product shelves (confirm their names and grouping with the founders). Keep Jen’s Sourdough and the cooler easy to find. The Tea Nook can introduce loose-leaf tea, matcha, and brewing tools, then point to the dedicated house blends page. The current herb-rack feature is a homepage section; retain the glimpse and link it to the new page. Use “What’s in the Shop” as the navigation entry.

**Books & a Place to Read** is a proposed entry in the shop guide. Show the small pew and the health and wellness books together. Invite visitors to take a book off the shelf, sit down, and spend time with a subject that interests them. Many titles are available to buy, and some stay in the shop for reference.

**Page and photo brief.** Each page should answer what a visitor will find, why Doug and Jen chose it, and one thing someone can learn or try in the shop. Include a real display or product photo and a useful next step. Address relevant health questions with evidence appropriate to the specific product and founder review before publication.

**Fermented Foods & Drinks** is the proposed visitor-facing name for the featured destination Doug described as probiotics. Lead with kombucha and water kefir, the two drinks visitors should picture today. Include miso as another fermented food. Mention green juice and microgreens under “Also in the cooler.” Photo request: frame the kombucha and water kefir together with both labels readable.

**Epigenetic Activators.** Begin with Doug’s aim: help visitors understand how the body uses the genes they inherit. Introduce gene activity through an everyday example involving food or environmental signals. Explain why naturally occurring plant compounds and nutrients caught the founders’ interest. For any account of a targeted effect, identify the compound or product, the pathway studied, and the evidence for that specific effect before founder review. Photo request: show the epigenetic display with its sign and identifiable products. Background for the writer: [National Human Genome Research Institute’s epigenomics fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Epigenomics-Fact-Sheet).

## Photo acquisition checklist

### Shop photos available for the local prototype

Doug's 15 originals are in [Static Site Images on Google Drive](https://drive.google.com/drive/folders/1k-o4J-Xid3pBl1JsQgM0MzvAsanKafTg). Use locally optimized copies for the prototype and review the crops with Doug and Jen on desktop and phone.

| Shop subject | Source files | Suggested placement |
| --- | --- | --- |
| Jen's sourdough | `9060.jpg` shows the engraved Wholesome Sourdough sign. `9061.jpg` shows the bakery case with packaged cookies, pancake mix and chalkboard prices. | Lead the bakery entry with the wooden sign. Use the case as a companion detail. Crop out the chalkboard so visitors call or stop in for today's selection. |
| Back-wall metal sign | `9062.jpg` shows the copper-colored tree emblem on the green wall. | Use on Our Story where the narrative reaches the first storefront. Crop the ceiling vent and keep the full circle and lettering visible. |
| Inside and outside | `20261222_145157.jpg` looks down the aisle toward the counter. `9059.jpg` shows the door and both front windows. | Pair the interior with the founder welcome. Use the exterior beside hours and directions so visitors recognize the entrance. Preserve both windows in the crop. |
| Nature’s Workshop | `9033.jpg` shows the herb rack. `9034.jpg` shows its wooden sign. | Use the jars for the homepage herb-rack glimpse. Try a phone crop of a few jars. Use the sign as a companion on the shop page. |
| Natural Remedies | `9035.jpg` shows the sign. `9036.jpg` shows the shelves below it. | The sign fits Our Approach. For the three equal homepage features, try separate crops from the left shelving unit in 9036: fire cider at upper left, colloidal silver beside it, and the brown house-blend tea packets below. Check sharpness at display size. |
| Whole Grains & Fresh Flour | `9037.jpg` shows the illustrated sign. `9038.jpg` shows the grain dispensers and wooden mill. | Lead the shop guide entry with the station. The close-up explains how someone can mill flour to take home. |
| Whole Coffee Beans | `9039.jpg` shows the sign. `9040.jpg` shows the Red Dirt Roasters bins and red grinder. | Use the station in the shop guide. Keep the grinder in frame so visitors see what they can do there. |
| Loose Leaf Teas | `9041.jpg` shows the illustrated infuser instructions. | Use beside loose-leaf tea or Learn, with the steps readable as page text. |
| Epigenetic Wellness | `9032.jpg` shows the tabletop display and gift baskets with the sourdough counter behind them. | Reserve for a section specifically about this display. A dedicated bakery photo will show Jen’s baking more clearly. |

**Next photos to take:** Three matching close-ups of fire cider, a house herbal tea blend, and colloidal silver, followed by a fresh bake at Jen’s counter. The shelf photo can stand in for the three product close-ups during local review.

**Existing founder photo for the first local review:** Doug identified [Doug and Jen together](https://drive.google.com/file/d/1gjkbGAGnX0mEUxXvVPpZ24qlQ8Kpo6Nx/view) (`dougnjen.jpg`) on Google Drive. Try this for the founder welcome and check the crop on desktop and mobile. It is a portrait of the founders together, not the proposed in-store counter shot.

Working list: 8 individual shots. Check approved existing photos before arranging a shoot. Tick each item once selected and record its filename.

- [ ] **01. First view inside the shop | Homepage opening.** Stand just inside the entrance, facing into the store as a first-time visitor would. Take a wide landscape photo showing several inviting displays and the path between them. Keep the main point of interest near the center so the photo also works as a vertical crop.
- [ ] **02. Fire cider | Featured products.** Photograph a finished bottle with the label facing the camera. If it reads clearly at small size, include the preparation jar behind it to connect the bottle to work done in the shop.
- [ ] **03. House herbal tea blends | Featured products.** Photograph a small grouping of your own labeled blends, with one facing forward and loose tea or the wooden blending bowl visible. The image should read clearly as a collection made by Back to Eden.
- [ ] **04. Colloidal silver | Featured products.** Photograph the product as customers see it on the shelf, with its label readable. Match shots 02–04 in light, crop, background, and apparent product size so none dominates.
- [ ] **05. A few jars on the herb rack | Shop guide.** Frame several neighboring jars straight on, close enough to read a few large-print labels. Keep a little of the rack in frame. Check glare on the glass and test the selected crop on a phone.
- [ ] **06. Jen’s sourdough | Shop guide.** Photograph a representative bake on the actual counter. Include enough of the counter to show where shoppers will find it; select a photo that can illustrate a changing assortment throughout the year.
- [ ] **07. The storefront from the sidewalk | Visit information, proposed.** Stand where a first-time visitor would approach. Include the business sign, entrance, and enough neighboring frontage to help someone recognize the door.
- [ ] **08. Doug and Jen together | Founder welcome, proposed.** Photograph both founders at the shop counter at a customer's eye level. Frame closely enough that visitors can recognize both people when they walk in.
- [ ] **09. Books and the reading pew | Shop guide.** Show the shelves and the seat in the same frame, with a few book titles readable if possible. Keep the seat visible in the phone crop.

If the natural remedies sign is readable in shot 01, reuse that image to illustrate the faith discussion. Otherwise consider a separate sign photo once its placement is decided.


**Opening image under founder review:** Doug reconsidered the room-first direction. The storefront expresses the founders’ vision; visitors should understand whose welcome and teaching they are encountering. Recommendation: compare checklist shot 01 (interior from the doorway) with a wider version of shot 08 (Doug and Jen recognizable at the counter with the real shop around them). Try both in the desktop and phone opening before choosing a lead image. Keep the founders' welcome, hours, address, and clear routes into the site in view, and preserve equal homepage prominence for fire cider, herbal tea blends, and colloidal silver.

**Whole-person philosophy and eight pillars confirmed by Doug:** Air, Sunlight, Grounding (Earthing), Water, Exercise, Rest, Balanced Emotions / Spirituality, and Nutrition. The founders' health-coaching education shaped their belief that these aspects of everyday life belong together. Candidate placement: a short introduction in the homepage welcome and a fuller explanation accessible through Education. For consistency, use the framework in the wellness app's plan-generation guide. Its current landing-page source uses a different pair of terms (Temperance and Trust); do not copy that list into the company site.

**Nutrition pillar scope:** In the proposed Our Approach overview, explain that Doug and Jen consider both what people eat and when they eat. Doug mentioned timing the last meal relative to bedtime and choosing keto-friendly meals as examples of subjects they might teach in greater depth. Save specifics for the education library if the founders choose to develop them. No launch article is required for either example.

**Homepage as trailhead:** Each main visitor journey starts on the homepage and stays accessible through navigation where appropriate. No virtual tour or dedicated room-by-room experience. Use representative shop photos, signs, and the readable herb-rack glimpse. Decide which visitor goals warrant a trail before laying out the homepage.

## Launch page structure

### Approved local prototype

| Page | What visitors will find |
| --- | --- |
| Home (`index.html`) | Doug and Jen’s faith-rooted welcome, portrait, front-door shop photo, approved coaching introduction and direct inquiry link, five featured product links, and a compact herb-rack glimpse. The arrival strip shows the shop address and hours. |
| What’s in the Shop (`shop.html`) | The physical shop areas first, then a compact directory of the five featured product pages. Jen’s Sourdough and Books & a Place to Read have their own sections. Product and area pages keep their existing URLs and return links. |
| Learn (`learn.html`) | An introduction to the founders’ educational material and the approved Facebook link. The loose-leaf infuser lesson lives in the Tea Nook and is linked from Learn. |
| Visit (`visit.html`) | Storefront photo, address, hours, tap-to-call number, email, and directions. |
| Join our community (`community.html`) | The local preview signup form. First name and email are required. The preview clears sample entries in the browser without submitting a subscription. |
| Health Coaching (`coaching.html`) | The approved introduction, process, prices, and inquiry form. |
| Our Story and Our Approach | The founders’ story and the eight-pillar approach at their existing URLs. |

The former homepage bookmarks `#learn`, `#visit`, and `#community` forward to their dedicated pages.

- Edit `src/site-data.json` for business hours, address, public phone, email, directions, the approved coaching introduction, and the five featured product names and URLs. The build derives the dialing link from the display number and the directions destination from the address.
- Edit `src/pages/` for page content and `src/templates/` for shared layout, header, footer, and homepage feature cards. Continue to edit styles, images, and preview interactions in `site/styles.css`, `site/assets/`, and `site/preview.js`.
- The Python standard-library build writes the generated HTML into `site/`. Edit the source files and rebuild after changes.

Run these commands from `C:\projects\b2edenstaticsite`.

```powershell
python build.py
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open [the local prototype](http://127.0.0.1:8000/). If the server is already running, rerun `python build.py` in another terminal and refresh. Review on desktop and at 390 px in the browser’s device toolbar. The mobile header keeps Join visible on arrival and returns on upward scroll.

### Historical first-prototype outline and possible launch stack

The earlier outline below records the initial homepage review and future launch discussion. The approved local prototype above governs the current pages, content placement, and preview commands.

**Proposed stack, pending Doug’s decision:** Build a separate Next.js App Router project with TypeScript, React, and Tailwind CSS, running on Node.js. Start the local homepage with static content and no external service dependencies. Use npm scripts; after installation, target `npm run dev` at `http://localhost:3000` for local review. For the functional launch, propose one Render Node Web Service serving pre-rendered public pages plus same-origin form and admin routes. Use a separate PostgreSQL database via Prisma, adapt the existing Resend mail pattern, and use durable object storage for founder-uploaded photos. Provision services only with explicit approval. Revisit deployment cost, mail delivery jobs, and asset storage at launch planning. A Render Static Site plus separate API is an alternative if independent deployments become valuable.

**VS Code handoff:** When Doug requests implementation, build this homepage only for local desktop and mobile review. Use the visual references below, label missing photo placeholders with their shot descriptions, and provide the exact preview command and local browser URL. Membership, coaching submissions, email, analytics, and admin workflows remain launch requirements; do not connect live services for this first visual review. Deployment requires a separate explicit go-ahead.

**Design references for the prototype:** Both existing projects use Cormorant Garamond headings, Source Sans 3 body text, cream backgrounds, and sage or forest green accents. The Activz guide uses a full branded banner; the wellness app uses a compact header and stacks its actions on phones. Proposal: use the shared type and colors, a compact header with the approved company logo, and real shop photography as assets become available.

**Where the developer should look first:**

- In `C:\projects\b2eActivz\index.html`, start with the embedded CSS at lines 29–37 for fonts and palette. Use its cream page background `#f5f2eb`, card surface `#faf8f3`, primary green `#4a7c59`, deep sage `#3a6149`, dark text `#1a2b1e`, and border `#ddd9ce` as the first-pass palette. Inspect the same file's section, button, spacing, and responsive styles. Its existing horizontal brand artwork is `images/B2EBanner-sm-noBG.png`; use it as a brand reference and confirm the compact logo asset with the founders.
- In `C:\projects\backtoeden`, use `app/globals.css` (imported by `app/layout.tsx`), `components/landing/header.tsx`, and `components/landing/hero-section.tsx` for the compact navigation, button hierarchy, spacing, and mobile stacking. Use the approved homepage outline to decide what those controls do on the company site.
- Treat both local checkouts as read-only. The outside inspiration sites informed visitor journeys; the two Back to Eden sites supply the visual references. Compare the prototype on desktop and at phone width, checking logo legibility, text contrast, photos, and visible hours.

Doug approved this sequence as presented. Photo choice, final wording, spacing, and mobile crops remain for local review.

1. **Header:** Navigation and Join our community, with hours visible on arrival. On mobile, the header returns when the visitor scrolls upward.
2. **Opening welcome:** Introduce Doug and Jen, the Nevada shop, and the belief in God as Creator that shapes their work. Place Health Coaching beside the welcome, or directly after it on phones, with local and video options.

   Both founders hold the **Certified Health Coach** credential from **Trinity School of Natural Health**. Doug supplied his certificate and confirmed that Jen’s carries the same designation. State the credential and school in the opening lines of the homepage coaching section and the dedicated Health Coaching page. Link the school name once on the coaching page. Suggested homepage wording for founder review: “We’re Doug and Jen, both certified health coaches through Trinity School of Natural Health. We work with you one on one, here in Nevada, Missouri, or by video.”
3. **Featured offerings:** Make all five featured product families visible and link each to its own page, as proposed in the updated shop direction above.
4. **Herb-rack glimpse:** Show a few readable jar labels and a path to What's in the Shop. Let visitors discover something without leaving the homepage.
5. **Learn and stay connected:** Offer the Facebook education archive at launch and invite visitors to join for direct updates.
6. **Visit and contact:** Group the storefront photo, directions, hours, phone, and email so visitors can recognize the entrance or call ahead.

**Client-led coaching meeting:** Doug and Jen explain the reasoning behind their recommendations, invite questions, and encourage the client. The client decides which changes to try, in what order, and at what pace. The educational goal is for the client to apply that reasoning independently to everyday choices. Describe the meeting in these terms when explaining the initial coaching package and the role of optional follow-up.

**How the coaches prepare a personal plan:** Start with the concerns that brought the client to coaching and clarify missing details. Review age, daily routines, eating patterns, and any diagnoses the client reports. Look for possible contributing factors and practical changes worth exploring. Organize the written plan around all eight pillars. Depending on the person, it may address meals, hydration, movement, sleep, grounding, emotional and spiritual well-being, herbs, or supplements. Set goals and, when appropriate, introduce changes in phases that fit the client's starting point. On the coaching page, use this sequence to explain the work included in the initial flat fee.

**Explain the value of coaching:** Show how the founders use the questionnaire, what work goes into a personal plan, what the client receives, and how the review meeting helps them use it. Explain optional follow-up separately. Keep pricing easy to find.

**Founder-approved launch pricing:** Display both fees before the inquiry form. The flat $100 initial fee includes reviewing the completed questionnaire, preparing a personal wellness plan, and meeting with the client to explain it. The same $100 package price applies in the shop and by video. Further coaching is optional at $50 per hour. These are the current rates, subject to later review.

**First contact for coaching:** Provide a short online inquiry form with a way to reply and a general prompt about what brought the visitor to coaching. Ask only enough to start a conversation. Keep medical history for the later intake. Route the inquiry to Doug and Jen separately from community email signups.

**Form storage and mail:** Doug confirmed that accepted form submissions must be stored in the company site's database, including membership signups and coaching inquiries. Reuse the server-side mail capability already used in the wellness app; its local source at `lib/email/service.ts` calls Resend. Verify the reusable interface and sender configuration during technical planning. Public pages submit to the company backend. Keep credentials server-side. Do not treat a coaching inquiry as consent to member email.

**Coaching inquiry follow-up:** Email the submitted message to the company inbox at info@b2edenwellness.com. Use an authorized site sender in From and the visitor's validated email address in Reply-To, so either founder can use the normal Reply action. Both founders can also open the original submission in the private admin page. Reading the original there does not require syncing subsequent email conversations.

**Visitor confirmation:** Once a coaching inquiry is saved, show confirmation on the page and send the visitor a brief email receipt. Let them reply to that receipt to reach the company inbox. Acknowledge receipt without repeating personal health details. The separate founder notification contains the full inquiry.

**Delivery and form review:** Handle email delivery separately from saving so a mail failure does not lose the inquiry or prompt the visitor to submit twice. Review remaining field requirements, length limits, server-side validation, duplicate and spam handling, access permissions, and retention before implementation.

**How coaching works today, as Doug described it:** A visitor may arrive with one concern and discover coaching while talking with a founder. Answer “How does it work?” early on the coaching page. The client completes an intake questionnaire, the coaches prepare a personal wellness plan, and they meet with the client to walk through it and explain it. Doug and Jen offer remote coaching and have yet to conduct their first remote plan review. They plan to meet by video, most likely Zoom, with Google Meet an alternative. For launch, describe the review as a video conversation and leave the platform flexible. Keep the customer example private.

- **Health Coaching** adds a sixth visitor path: “I want personal help putting some of this into practice.” Founder priority: make coaching prominent and make clear that one-on-one coaching is available remotely. This gives distant visitors a service they can use before retail sales go online. **Confirmed homepage placement:** introduce Health Coaching beside the founder welcome, clearly offering in-person and video sessions. Immediately below, give fire cider, house herbal tea blends, and colloidal silver equal space. Proposed main navigation label: Health Coaching. Give the service its own page describing whom it serves, what working together looks like, and how to inquire. Confirm those details with Doug and Jen. Group coaching is a future business opportunity; format, timing, and enrollment remain open.
- **Our Story** is a separate page. Introduce Doug and Jen, the years of learning at home, the farmers market, and the faith behind opening the storefront.
- **Learn** opens with a short introduction to Doug and Jen's educational work and a clearly labeled link to their existing Back to Eden Facebook Page. No archive migration is needed for launch. New pieces published through the founder admin will build the on-site library after launch.
- **Our Approach** is a separate page. Explain the founders' whole-person philosophy and the eight confirmed pillars. The wellness assessment is outside the company site's visitor journeys.

### Visitor journeys to study

- [Anne Frank House: explore the Annex](https://www.annefrank.org/en/anne-frank/secret-annex/) — Doug found a house-centered tour excessive for the company site.
- [HHMI: Scroll and Explore](https://www.beautifulbiology.org/scroll-and-explore) — Doug admired the educational presentation but chose a simpler experience for launch.
- [Patagonia: Product Care & Repair](https://www.patagonia.com/repairs/) — Doug chose the shared starting point for several visitor paths as the useful idea.

**First walkthrough selected: a curious newcomer.** Working scenario: a friend sends the homepage to someone who knows neither founder. From a phone, the visitor can identify the people, place, and purpose and see hours. Doug chose to give visitors a glimpse of the herb rack directly on the homepage: they can read a few jars right there. Keep the three featured product families equally prominent up front. A successful visit can end with the person remembering the shop and wanting to visit, even without signing up.

## Decisions still open


1. **Founder voices.** Decide how Doug and Jen want to share their welcome and story, including where a photo, personal introduction, or video would help.
2. **Homepage priority confirmed; outline to review.** Local and distant visitors should immediately want to experience the space and meet Doug and Jen, even if a trip is impractical. Let visitors discover what the business offers as they scroll. Model self-guided learning on the actual storefront window, signs, and jar labels. Retrieve approved window wording before drafting. Show verified hours directly on the homepage at desktop and phone sizes, with no click, hover, or menu required. Proposed: pair hours with the street address and reserve taps for actions such as calling, getting directions, or reading further.
3. **Scope and upkeep.** Consider visit details, founder story, a photographed shop guide, education, contact options, confirmed events, and links to existing services. Decide who can maintain each feature and which features wait.
4. **Visual direction and assets.** Inspect the live [Activz guide](https://activz.b2edenwellness.com/) and [wellness app](https://www.b2edenwellness.com/), plus their local sources at `C:\projects\b2eActivz` and `C:\projects\backtoeden`. Compare desktop and mobile layouts, logos, type, colors, imagery, spacing, and buttons. Identify approved assets and photos still needed.
5. **Store and contact facts.** Verify intended public information against the internal Business Quick Info source of truth. Confirm opening status and hours before drafting visit information. Doug supplied `info@b2edenwellness.com` as the customer address.
6. **Structure and local review.** Document each page’s purpose and action, the homepage section order and rationale, content owners, build choice, exact local preview command and URL, and desktop/mobile acceptance checks.
7. **Domain and hosting.** Founder-supplied starting point, pending verification: the bare domain redirects to www, which serves the public wellness app in Render’s UAT environment. If the company site takes either address, establish and test the app’s new home, sign-in flow, verification emails, and shared plan links before switching traffic. Preserve Google Workspace incoming mail and Resend app mail records. Consider Render Static Sites and agree on hosting after scope is settled.

## Community invitation

**Founder direction on joining:** Joining is a primary launch call to action. Visitors should recognize the invitation from anywhere on the public site, including on phones, while remaining free to read and explore at their own pace.

**Mobile header confirmed:** On every public page, show “Join our community” in the header on arrival, outside the collapsed menu. Hide the header while scrolling down and bring it back on upward scroll, even midway through a shop description or article. During phone review, check that the visitor can reach Join without returning to the top.

**Marketing proposal for review:** Pair the header action with a fuller invitation at natural stopping points, such as after the herb-rack glimpse. Explain the value in Doug and Jen's voices. Avoid interrupting visits with overlays or leading with a discount.

**Signup fields confirmed:** First name and email address are both required.
