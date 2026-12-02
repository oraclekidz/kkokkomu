# -*- coding: utf-8 -*-
"""English edition — selected stories.

Five pieces from the Korean archive, rewritten in English for a global
reader rather than translated line by line. Every fact, number, patent
number and source stays as it is in the Korean original (data/*.py, and
story.html for S1); only the telling is new. Each piece carries one short
note "from the patent desk" by Rarasister (10 years in patent practice).

Fields follow the Korean story dicts so build_site.py can render both
editions with the same helpers. `note` is inserted after the act whose
`no` it names.
"""

EN_STORIES = [
    # ------------------------------------------------------------------ S1
    {
        "id": "s1",
        "no": 1,
        "label": "S1",
        "cat": "Brand secrets",
        "crumb": "The cup sleeve",
        "title": "Why Starbucks Built Its Cup Sleeve Around Someone Else’s Patent",
        "short": "The sleeve Starbucks had to design around",
        "deck": "In 1989 a father in Portland spilled coffee in a drive-thru and started a company. Eight months of negotiation with Starbucks failed — and Starbucks answered with a different structure instead of a lawsuit.",
        "excerpt": "One paper band around a hot cup. After eight months of talks collapsed, Starbucks chose a different structure rather than a courtroom.",
        "ptitle": "Cup holder",
        "inventor": "Jay Sorensen",
        "filed": "9 Nov 1993",
        "granted": "20 Jun 1995",
        "minutes": 6,
        "date": "2026-11-01",
        "desc": "US 5,425,497, the cup sleeve patent by Jay Sorensen, and how Starbucks designed around it with the corrugated Coffee Clutch.",
        "ogdesc": "US 5,425,497. Eight months of negotiation failed, so Starbucks chose a different structure.",
        "byline_src": "USPTO filings · Smithsonian Magazine",
        "fig": {
            "img": "us5425497-fig4.png",
            "tag": "FIG. 04",
            "left": "CUP HOLDER",
            "alt": "Drawing 4 of US 5,425,497, “Cup holder”: the sleeve surface unfolded, with the path of spilled liquid running between the raised dimples.",
            "cap": "US 5,425,497, “Cup holder” — FIG. 4 (1995). The original drawing traces the path of liquid running down between the dimples.",
            "src": "Original drawing · Google Patents",
            "w": 1147,
            "h": 835,
            "cardcap": "US 5,425,497 · Cup holder",
        },
        "lede": "On 20 June 1995 the United States Patent and Trademark Office registered patent 5,425,497. Its title is “Cup holder”. The invention is nothing more than a band of paper wrapped around a cup, and it effectively finished the way we carry hot coffee by hand. Yet the sleeve sold by the company that sells the most coffee, Starbucks, is built to a different structure — because it had to be a different invention under the law.",
        "acts": [
            {
                "no": "01",
                "title": "A hot cup of coffee started it",
                "paras": [
                    "Portland, Oregon, 1989. Jay Sorensen had sold a gas station and was working as a real-estate agent. On the way to dropping his daughter at school he bought coffee at a drive-thru. The lid had not quite seated. The cup was too hot to hold, he let go, and twelve ounces went over his knees. The burn healed quickly. The inconvenience did not. Why does a hot drink have no handle?",
                    "The answer of the day was “double-cupping” — two cups, one inside the other. Twice the waste, twice the cost. Sorensen thought instead of a band wrapped around a hot cup only while it is carried. He first considered corrugated board, but the price did not work. So he embossed raised dimples into cheap compressed paperboard. Air caught between paper and hand carries heat far more slowly than paper does, and the band stays cool enough to hold. In 1991 he gave it a name: the Java Jacket.",
                    "Sales began from the trunk of a car. Coffee People, an Oregon chain, placed the first order; a few weeks later, at a coffee expo in Seattle, he sold a hundred cases in half an hour. Sorensen later said that at that moment he felt like a rock star.",
                ],
            },
            {
                "no": "02",
                "title": "Eight months, then a dead end",
                "paras": [
                    "In 1993 he founded a company and filed a patent application on 9 November — application 08/150,682. Starbucks, growing fast in Seattle, was interested in the product. The problem was the terms. Starbucks wanted exclusive supply, spent eight months asking for changes to the specification and pushed hard on price. Sorensen would not take the deal. The negotiation collapsed.",
                    "The patent issued on 20 June 1995. Sorensen sent Starbucks a warning letter, calling the sleeve it was using a direct infringement of his patent. That was the opening of a patent fight. Had the story ended there it would be an ordinary dispute record. Instead, Starbucks chose another road rather than pushing the fight through court.",
                ],
                "timeline": {
                    "title": "Timeline — 1989 to 1995",
                    "sub": "Portland → Seattle",
                    "items": [
                        {"year": "1989", "tag": "PRELUDE", "h": "Coffee spilled at a drive-thru", "p": "On the way to school, twelve ounces go over his knees, and the problem becomes how to hold a hot cup with one hand."},
                        {"year": "1991", "tag": "LAUNCH", "h": "The Java Jacket", "p": "The first sleeve, dimpled into compressed paperboard. First sale to Coffee People; a hundred cases in thirty minutes at a Seattle expo."},
                        {"year": "1993", "tag": "FILED", "h": "A company, and an application", "p": "Java Jacket is founded. Filed on 9 November as 08/150,682. Eight months of talks with Starbucks end without a deal."},
                        {"year": "1995", "tag": "GRANTED", "h": "20 June: US 5,425,497", "p": "“Cup holder” issues. Sorensen sends a warning letter; Starbucks answers with a design-around.", "key": True},
                    ],
                },
            },
            {
                "no": "03",
                "title": "A patent protects a sentence, not an idea",
                "paras": [
                    "The strength of a patent lives not in the inventor’s head but in the claims. Claim 1 of US 5,425,497 describes a band surrounding a cup whose inner face carries a dense array of hemispherical dimples, creating a layer of air between band and cup. What the patent protects is not the thought “wrap paper around a cup” but “a structure that makes an air layer out of hemispherical dimples”.",
                    "That difference decided everything. LBP Manufacturing, which supplied Starbucks, produced the “Coffee Clutch”: corrugated board stood on edge, flutes running vertically inside and a smooth paper face outside. Air trapped between the flutes insulates, and the smooth outer face takes print and logo. The purpose is the same; the structure is not. There are no hemispherical dimples, so a literal reading of the claim does not reach the Coffee Clutch — which took out its own patent.",
                ],
                "tip": {
                    "label": "Plain terms",
                    "h": "What is a design-around?",
                    "paras": [
                        "A patent does not monopolize an idea. It monopolizes <b>the structure and the method written in the claims</b>. So the inventor’s job is to write the claim as wide and as precise as possible, and the competitor’s job is to find a different structure that steps past that sentence. That is a design-around.",
                        "Changing the wording alone is not enough. Where the expression differs but the invention is substantially the same, the <b>doctrine of equivalents</b> can still find infringement — so a design-around has to make a difference in the real structure, not in the prose. Sorensen’s patent held the dimple; what Starbucks made was the flute.",
                    ],
                },
                "quiz": {
                    "q": "How did Starbucks get around Sorensen’s patent?",
                    "opts": [
                        "It paid a license and became an official licensee",
                        "It used the flutes of corrugated board instead of hemispherical dimples to make the same insulation",
                        "It won a lawsuit and had the patent invalidated",
                    ],
                    "correct": 1,
                    "answer": "The answer is <b>B</b>. Starbucks’s “Coffee Clutch” stands the flutes of corrugated board on edge to trap air. Sorensen’s claim requires hemispherical dimples, so literal infringement does not arise. It is the textbook design-around: same problem — a hot cup — solved with a different structure.",
                },
            },
            {
                "no": "04",
                "title": "What won was another door",
                "paras": [
                    "In 1996 Starbucks began working with environmental groups, opening a packaging dialogue with the Alliance for Environmental Innovation at the Environmental Defense Fund. Research found that around 60% of its drinks left the counter double-cupped. In January 1997 the company removed the second cup and made the corrugated sleeve standard. Under the same agreement the sleeve used 45% less material than a second cup, and 60% of its fiber came from post-consumer recycled material.",
                    "The sleeve entered daily life through a different door: “environmentally friendly packaging”. Sorensen’s claim stood, Starbucks’s structure survived, and coffee drinkers walked with their cups as if nothing had happened. Java Jacket still makes more than a billion sleeves a year.",
                    "The hero of this story is not the patent but the negotiation. Sorensen refused exclusivity, and that refusal made him the owner of a company that has run for more than thirty years. Starbucks changed its design instead of suing, and that choice became the default in stores around the world. A patent does not decide who wins and who loses. It decides how loudly you can speak at the negotiating table.",
                ],
            },
        ],
        "note": {
            "after": "03",
            "h": "A dimple is a limitation",
            "paras": [
                "Sorensen’s claim is a structure claim, and the dimples are a structural limitation — not decoration. In examination the question is whether the shape and arrangement of those dimples differ from the nearest sleeve in the prior art; in litigation the same words decide infringement. Two habits worth taking from the file: describe the air gap through a specific geometry, and claim the geometry you can actually manufacture at speed. The second is what kept the patent narrow enough to hold.",
            ],
        },
        "quote": [
            "A patent is not a fence around an idea. It is a fence built out of one exact sentence. The way to win and the way to avoid both live inside that sentence.",
            "— Rarasister",
        ],
        "sources": [
            ["US 5,425,497, “Cup holder” (full text)", "https://patents.google.com/patent/US5425497A/en", "USPTO published document (filed 9 Nov 1993 / granted 20 Jun 1995)"],
            ["Smithsonian Magazine, “How the Coffee Cup Sleeve Was Invented” (2013)", "https://www.smithsonianmag.com/arts-culture/how-the-coffee-cup-sleeve-was-invented-119479/", "The Portland spill, the Java Jacket, the Starbucks talks"],
            ["Starbucks and the Alliance for Environmental Innovation, packaging dialogue (1997)", "", "Double-cup share and sleeve material figures"],
        ],
        "tail": [
            "So why could LEGO keep eight small studs on a brick for more than sixty years?",
            "When the 1958 brick patent expired, copying the brick was still not easy. If the patent was not what protected it, what was? The next story picks it up.",
        ],
    },

    # ------------------------------------------------------------------ S2
    {
        "id": "s2",
        "no": 2,
        "label": "S2",
        "cat": "Brand secrets",
        "crumb": "The LEGO brick",
        "title": "Why LEGO Could Keep Eight Studs on a Brick for Sixty Years",
        "short": "LEGO, and eight studs on a brick",
        "deck": "There were plenty of building toys. LEGO won on clutch power — the grip between the studs on top of a brick and the tubes inside the one below. The drawing filed in Denmark on 28 January 1958 became the constitution of a toy empire.",
        "excerpt": "There were plenty of building toys. LEGO won on clutch power, and what the law protected was a small stud on top of a brick.",
        "ptitle": "Toy building brick",
        "inventor": "Godtfred Kirk Christiansen",
        "filed": "28 Jul 1958 (Denmark 28 Jan 1958)",
        "granted": "24 Oct 1961",
        "minutes": 6,
        "date": "2026-11-02",
        "desc": "Where the LEGO brick’s clutch power came from: US 3,005,282 “Toy building brick”, the 1978 expiry, and the 2010 EU court ruling.",
        "ogdesc": "A brick filed by a small Danish toy company in 1958. After the patent ended, what kept LEGO standing?",
        "byline_src": "USPTO filings · LEGO Group · CJEU judgment",
        "fig": {
            "img": "us3005282-fig1.png",
            "tag": "FIG. 01",
            "left": "TOY BUILDING BRICK",
            "alt": "Drawing 1 of US 3,005,282, “Toy building brick”: eight cylindrical studs rising from the top of a brick, with the coupling tubes shown underneath.",
            "cap": "US 3,005,282, “Toy building brick” — FIG. 1 (1961). The studs on top (21) and the tubes beneath (22) engage to produce the clutch.",
            "src": "Original drawing · Google Patents",
            "w": 656,
            "h": 510,
            "cardcap": "US 3,005,282 · Toy building brick",
        },
        "lede": "On 24 October 1961 the USPTO registered patent 3,005,282. Its title is “Toy building brick”. The papers came from a small toy company in Billund, Denmark, and the applicant was named Godtfred Kirk Christiansen. Without this one drawing, the company we now call LEGO might not exist.",
        "acts": [
            {
                "no": "01",
                "title": "A carpenter’s toy, and the 1949 imitation",
                "paras": [
                    "LEGO began with wood, not plastic. In 1932 the carpenter Ole Kirk Christiansen found work had dried up in the Depression and started making wooden toys. The company name came from the Danish “leg godt” — play well. The factory burned in 1942; in 1947 he brought in one of the earliest injection molding machines in Denmark. That was the moment a place opened for plastic to push wood aside.",
                    "In 1949 LEGO brought out a plastic brick called the “Automatic Binding Brick” — studs on top, hollow underneath, much like the block we know. But LEGO was not first. Hilary Fisher Page had patented a “Kiddicraft” brick in Britain in 1947, and LEGO took cues from that structure. The clutch of the early LEGO brick was weak. A child had only to knock a tower lightly for it to come down.",
                ],
            },
            {
                "no": "02",
                "title": "28 January 1958: a tube underneath",
                "paras": [
                    "Godtfred Kirk Christiansen, who had taken over his father’s company, was looking at a different problem. Unless a brick locked with a click, children would stack six and lose interest. The improvement he filed with the Danish patent office on 28 January 1958 looks trivial: a tube standing inside the brick. The stud of the brick above enters the tube of the brick below and creates friction and air resistance, and that force holds the two together.",
                    "The real advantage of the structure was not force but tolerance. However precise injection molding is, every brick varies by hundredths of a millimeter. The tube absorbed that error and kept the grip. The 1958 drawing, then, was not a patent of shape but a patent of engagement. The US application was filed on 28 July of the same year and granted on 24 October 1961; the owner was Interlego AG, the inventor Godtfred.",
                ],
                "timeline": {
                    "title": "Timeline — 1932 to 1963",
                    "sub": "Billund → the world",
                    "items": [
                        {"year": "1932", "tag": "START", "h": "A carpenter starts making toys", "p": "Wooden toys through the Depression. The name comes from “play well” (leg godt)."},
                        {"year": "1949", "tag": "BRICK", "h": "The Automatic Binding Brick", "p": "The first plastic brick, informed by the Kiddicraft brick. The clutch was still weak."},
                        {"year": "1958", "tag": "FILED", "h": "28 January: the brick with a tube", "p": "Stud and tube engage to give both clutch power and tolerance for molding error."},
                        {"year": "1961", "tag": "GRANTED", "h": "24 October: US 3,005,282", "p": "“Toy building brick”. The engagement structure becomes a sentence the law can enforce.", "key": True},
                        {"year": "1963", "tag": "MATERIAL", "h": "The switch to ABS", "p": "From cellulose acetate to ABS. Dimensional stability and gloss support the clutch even better."},
                    ],
                },
                "tip": {
                    "label": "Reading a patent",
                    "h": "The patent held the tube, not the brick",
                    "paras": [
                        "The claims of US 3,005,282 go past “a block with studs on top and a tube underneath” to define the relationship in which a stud enters a tube and engages by friction. Copy the studs alone and you have not avoided the patent; take the tube out and the clutch disappears.",
                        "Patent law calls this a <b>structural limitation</b>. An inventor cannot monopolize the idea (blocks that press together). Instead the inventor writes down the concrete structure that realizes the idea, and is protected for the reach of that sentence.",
                    ],
                },
            },
            {
                "no": "03",
                "title": "What remained after the patent ended",
                "paras": [
                    "The term of a US patent was then seventeen years from grant. In 1978 the LEGO brick patent became public property. Copies poured out at once. Canada’s Mega Bloks had sold bricks compatible with LEGO since 1985, and LEGO fought in Canadian courts on trademark and design rights. The court held that the shape of the brick came from its function, and did not side with LEGO.",
                    "In 2010 the Court of Justice of the European Union went the same way. The three-dimensional trademark LEGO had registered for its red brick is invalid. The heart of the ruling: the shape is “necessary to obtain a technical result”, so it cannot be monopolized as a trademark. Reviving the same monopoly by trademark after the patent expires is not allowed.",
                    "And still LEGO did not collapse. Three things remained: mold precision managed to a hundredth of a millimeter, the brand “LEGO System” built over sixty years, and the user’s expectation that a brick will click equally with another company’s brick. A patent disappears on the day its sentence ends. The manufacturing capacity that held the sentence up does not.",
                ],
                "quiz": {
                    "q": "Why could LEGO keep the brick after the patent expired?",
                    "opts": [
                        "It applied to extend the patent beyond 1978",
                        "It stopped copies entirely with a three-dimensional trademark",
                        "What held the clutch moved from the patent’s sentence to manufacturing precision and the brand",
                    ],
                    "correct": 2,
                    "answer": "The answer is <b>C</b>. The patent expired in 1978 and the 3D trademark fell in 2010, but LEGO kept its mold precision, the “LEGO System” brand, and the expectation of compatibility. The patent protected a structure; what protected the company was the ability to keep making that structure.",
                },
            },
        ],
        "note": {
            "after": "02",
            "h": "Draw the interface, not the object",
            "paras": [
                "What is claimed is not “a block with studs” but the specific relation between stud and tube — a structural limitation a competitor must either copy or lose the clutch. This is why the drawings in the file matter as much as its words: the tube is shown in section, at scale, with the stud it receives. When you draft a mechanical claim, draw the interface.",
            ],
        },
        "quote": [
            "A patent is not the end of an invention but its beginning. On the day the sentence expires, only the company that could actually make it remains.",
            "— Rarasister",
        ],
        "sources": [
            ["US 3,005,282, “Toy building brick” (full text)", "https://patents.google.com/patent/US3005282A/en", "USPTO published document (filed 28 Jul 1958 / granted 24 Oct 1961)"],
            ["LEGO Group, Our History", "https://www.lego.com/en-us/aboutus/lego-group/the-lego-group-history", "Founded 1932, the brick in 1949, ABS in 1963"],
            ["CJEU, C-48/09 P (Lego Juridiske v OHIM, 2010)", "https://curia.europa.eu/juris/liste.jsf?num=C-48/09", "The ruling invalidating the brick’s 3D trademark"],
        ],
        "tail": [
            "So why did “slide to unlock” die in court before it died on the phone?",
            "In January 2007 Steve Jobs slid a finger across a stage. The gesture became a patent in 2011 and was invalidated in 2016 — but the feature had already gone. The next story picks it up.",
        ],
    },

    # ------------------------------------------------------------------ S5
    {
        "id": "s5",
        "no": 5,
        "label": "S5",
        "cat": "Brand secrets",
        "crumb": "Slide to unlock",
        "title": "Why “Slide to Unlock” Died in Court Before It Died on the Phone",
        "short": "Slide to unlock, nine years of patent",
        "deck": "In January 2007 Steve Jobs slid a finger across a stage. The gesture became a patent in 2011 and was invalidated at the Patent Trial and Appeal Board in 2016. The feature itself had disappeared earlier.",
        "excerpt": "One finger to unlock a screen. Apple patented the gesture, a rival tore the patent down — and the feature had already left the building.",
        "ptitle": "Unlocking a device by performing gestures on an unlock image",
        "inventor": "Imran Chaudhri and three others",
        "filed": "2 Jun 2009 (priority 2005)",
        "granted": "25 Oct 2011",
        "minutes": 6,
        "date": "2026-11-04",
        "desc": "Apple’s “slide to unlock” patent US 8,046,721: the grant, the invalidation, Apple v. Samsung, the Neonode N1 prior art, and Face ID.",
        "ogdesc": "A patent granted in 2011 and invalidated in 2016, because of a 2003 Swedish phone.",
        "byline_src": "USPTO filings · PTAB · court reporting",
        "fig": {
            "img": "us8046721-fig4.png",
            "tag": "FIG. 4A · 4B",
            "left": "UNLOCK IMAGE",
            "alt": "Drawings 4A and 4B of US 8,046,721, “Unlocking a device by performing gestures on an unlock image”: two states of a finger moving across a lock screen to unlock it.",
            "cap": "US 8,046,721 — FIG. 4A · 4B (2011). Move a finger along the unlock image (402) and the device unlocks (404). 4A and 4B show two directions of the slide.",
            "src": "Original drawing · Google Patents",
            "w": 988,
            "h": 1400,
            "cardcap": "US 8,046,721 · Slide to unlock",
        },
        "lede": "On 25 October 2011 Apple received patent 8,046,721. Its title is “Unlocking a device by performing gestures on an unlock image”. The inventors are Imran Chaudhri, Bas Ording, Freddy Anzures and Marcel van Os. The gesture shown on a San Francisco stage in January 2007 became a document four years later.",
        "acts": [
            {
                "no": "01",
                "title": "Keeping a pocket from dialing",
                "paras": [
                    "When touchscreens first appeared, the biggest problem was accidental input. A screen touching a finger inside a pocket made calls, deleted photographs and drained batteries. Early smartphones used a small button on the side to lock the screen and the same button to wake it. The button was small, and it was hard to press with a gloved hand.",
                    "Apple’s design team found another answer. Make unlocking something you have to do on purpose, and a chance touch in a pocket will not do it. Draw a bar at the bottom of the screen, and require a finger to be placed on it and pushed to the end. In the drawing, 402 is the unlock image, 404 the path the finger travels, and 406 the handle that moves along with it. 4A and 4B show that pushing in different directions gives the same result.",
                    "The claims do not recite the phrase “slide to unlock”. They define a condition: display an unlock image, and unlock only when contact falls within a predefined area of that image. That is why competitors could not escape simply by changing the words or removing the arrow. But if the condition became too common, the patent could be invalidated.",
                ],
            },
            {
                "no": "02",
                "title": "Winning the trial, losing the review",
                "paras": [
                    "In 2011 Apple sued Samsung. In 2012 a California jury found that Samsung had infringed Apple’s patents and designs and awarded about 1.05 billion dollars. “Slide to unlock” was one of the representative patents in that case. A gesture on a screen had become a dispute worth billions.",
                    "The patent’s fate, however, was decided not in a courtroom but at the Patent Trial and Appeal Board. Samsung petitioned for review on the ground that the invention was not new, and in 2016 the board did not side with Apple. The key prior art was a 2003 Swedish handset, the Neonode N1, which already unlocked by swiping a finger up from the bottom of the screen. Apple argued the difference that the unlock image moves with the finger; the board found that obvious to a person of ordinary skill.",
                    "The Federal Circuit affirmed, and the patent was effectively over. The irony came next. When the iPhone X removed the home button and introduced Face ID in 2017, the gesture itself disappeared. The feature did not die after the patent; the feature went first, and the patent followed it.",
                ],
                "timeline": {
                    "title": "Timeline — 2005 to 2017",
                    "sub": "Cupertino → court",
                    "items": [
                        {"year": "2005", "tag": "PRIORITY", "h": "Work on the lock screen begins", "p": "The priority date this patent claims, carried forward through several applications."},
                        {"year": "2007", "tag": "STAGE", "h": "January: the iPhone is announced", "p": "The slide-to-unlock gesture is demonstrated on stage."},
                        {"year": "2011", "tag": "GRANTED", "h": "25 October: US 8,046,721 issues", "p": "The relation between unlock image and gesture hardens into claims."},
                        {"year": "2012", "tag": "VERDICT", "h": "The Apple v. Samsung jury", "p": "A verdict of about $1.05 billion; “slide to unlock” becomes a headline issue."},
                        {"year": "2016", "tag": "INVALID", "h": "The PTAB invalidates the patent", "p": "The 2003 Neonode N1 is accepted as prior art. The Federal Circuit affirms.", "key": True},
                        {"year": "2017", "tag": "GONE", "h": "iPhone X and Face ID", "p": "The gesture goes the way of the home button."},
                    ],
                },
                "tip": {
                    "label": "Plain terms",
                    "h": "What is prior art?",
                    "paras": [
                        "To get a patent an invention must be <b>new</b> and <b>not obvious</b>. The yardstick is prior art: everything made public before the filing date, including papers, patents, product manuals and even video.",
                        "Prior art does not disappear because “I did not know about it”. The board asks whether the invention is a simple combination of prior art and whether it produces a surprising effect. The Neonode N1 sold only in small numbers in Sweden, but its manual and screens were public — and that was enough to bring the patent down.",
                    ],
                },
            },
            {
                "no": "03",
                "title": "A patent outlives the product",
                "paras": [
                    "A patent lives twenty years. A smartphone interface changes in three. Is that structure good or bad for the company holding it? For Apple the answer is both. The patent stopped competitors using the gesture, and in the meantime Apple planted the habit: slide, and it opens. By the time the patent was invalidated, that habit was no longer Apple’s. Everyone had it.",
                    "So Apple made the next gesture: looking at your face. Since 2017 “slide to unlock” survives only on the patent list. A patent protects an invention, but it cannot hold an invention forever. What protects a company is the ability to keep producing the next gesture.",
                ],
                "quiz": {
                    "q": "What was the decisive reason the “slide to unlock” patent was invalidated?",
                    "opts": [
                        "Apple stopped paying the maintenance fees",
                        "Prior art such as the 2003 Neonode N1 already used the same approach",
                        "Samsung bought the patent from Apple",
                    ],
                    "correct": 1,
                    "answer": "The answer is <b>B</b>. The PTAB found that the 2003 Swedish handset Neonode N1 already disclosed unlocking by swiping up the screen. Apple’s claimed difference — that the unlock image moves with the finger — was judged obvious to a person of ordinary skill.",
                },
            },
        ],
        "note": {
            "after": "02",
            "h": "The search window is the priority year",
            "paras": [
                "This is the clearest case of a claim written around a user’s mental model rather than a mechanism — and of how much that costs when the prior art turns out to be a phone almost nobody bought. What “obvious to a person of ordinary skill” means is judged at the priority date, not at the filing date. A catalog that is one year older can end a decade of litigation.",
            ],
        },
        "quote": [
            "An interface patent aims at a habit, not a sentence. The moment the habit becomes everyone’s, the sentence protects nothing.",
            "— Rarasister",
        ],
        "sources": [
            ["US 8,046,721, “Unlocking a device by performing gestures on an unlock image”", "https://patents.google.com/patent/US8046721B2/en", "Filed 2 Jun 2009 / granted 25 Oct 2011, Apple"],
            ["US 7,479,949, “Touch screen device, method, and graphical user interface…”", "https://patents.google.com/patent/US7479949B2/en", "Apple’s touch-UI patent of the same period, cited alongside it in the litigation"],
            ["Reuters, reporting on the PTAB invalidation of US 8,046,721", "https://www.reuters.com/article/us-apple-samsung-idUSKCN0VJ1Z0", "The board’s 2016 decision"],
        ],
        "tail": [
            "So how did one button become an invention?",
            "In 1997 Amazon filed “a method and system for placing a purchase order” — a flow, not a machine. A patent examiner had to decide whether pressing one button could be an invention. The next story picks it up.",
        ],
    },

    # ------------------------------------------------------------------ S9
    {
        "id": "s9",
        "no": 9,
        "label": "S9",
        "cat": "Brand secrets",
        "crumb": "Amazon 1-Click",
        "title": "The Patent on Buying Something With One Button",
        "short": "Buying something with one button",
        "deck": "On 12 September 1997 Amazon filed “a method and system for placing a purchase order via a communications network”. What the 1999 patent protected was not technology but a flow: keep the address and the card, then finish the order in a single click.",
        "excerpt": "Ordering without a cart, in one action. Amazon tied the flow down as a patent, and competitors could not use the button.",
        "ptitle": "Method and system for placing a purchase order via a communications network",
        "inventor": "Peri Hartman and three others",
        "filed": "12 Sep 1997",
        "granted": "28 Sep 1999",
        "minutes": 6,
        "date": "2026-11-06",
        "desc": "Amazon’s 1-Click patent US 5,960,411: storing address and payment so an order takes one click, the grant, and the argument it started.",
        "ogdesc": "Amazon’s 1-Click patent, granted in 1999: what it protected, and why it was argued about.",
        "byline_src": "USPTO filings · Amazon · court records",
        "fig": {
            "img": "us5960411-fig1a.png",
            "tag": "FIG. 1A",
            "left": "1-CLICK ORDERING",
            "alt": "Drawing 1A of US 5,960,411: a screen flow with a product summary, a shopping cart button, and the “Buy item and ship to” 1-Click order button.",
            "cap": "US 5,960,411 — FIG. 1A (1999). The drawing keeps the on-screen line “NEW! Order faster with 1-click! (You can cancel within 90 minutes)”.",
            "src": "Original drawing · Google Patents",
            "w": 796,
            "h": 1400,
            "cardcap": "US 5,960,411 · 1-Click ordering",
        },
        "lede": "Patent 5,960,411, granted on 28 September 1999, has a long title: “Method and system for placing a purchase order via a communications network”. The inventors are Peri Hartman, Jeffrey Bezos, Shel Kaphan and Joel Spiegel. The drawing shows a product description, an add-to-cart button, and one small button reading “Buy item and ship to”.",
        "acts": [
            {
                "no": "01",
                "title": "People left at the cart",
                "paras": [
                    "Amazon in 1997 was an online bookshop. Books were cheap and shipping was slow. The problem was the checkout screen. Pick a product, put it in the cart, type the delivery address, type the card number, press confirm — five steps, and people left in between. Today we call it cart abandonment.",
                    "Amazon’s answer was not technology but procedure. Store the delivery address and payment details on the customer’s first order, and from then on let a single button on the product page finish the order. “1-Click”. On 12 September 1997 the company filed the procedure as a patent. Figure 1A keeps the screen as it was, down to the note that the order could be cancelled within 90 minutes.",
                ],
            },
            {
                "no": "02",
                "title": "Can a procedure be an invention?",
                "paras": [
                    "From the late 1990s, the United States accepted that business methods could be patented. The landmark is the Federal Circuit’s 1998 State Street decision: software and business methods implemented on a computer can be patentable subject matter. Amazon’s 1-Click patent sat on that current.",
                    "In December 1999 Amazon sued Barnes & Noble over “Express Lane”. The court did not grant an immediate injunction, and after a long dispute the two companies settled. In a 2007 reexamination some claims were confirmed again, and the patent expired in 2017. In the meantime “1-Click” became an Amazon trademark, and other stores built the same flow under the name “Buy now”.",
                    "The argument around the patent continues. One side says designing a user experience deserves protection; the other asks how far a one-button flow can be an invention. A patent does not answer the question. It only makes the question something a court can hear.",
                ],
                "timeline": {
                    "title": "Timeline — 1997 to 2017",
                    "sub": "Seattle → court",
                    "items": [
                        {"year": "1997", "tag": "FILED", "h": "12 September: 1-Click is filed", "p": "Store the address and payment, and finish the order with a single click."},
                        {"year": "1999", "tag": "GRANTED", "h": "28 September: US 5,960,411 issues", "p": "“A purchase order method and system” becomes a patent."},
                        {"year": "1999", "tag": "LAWSUIT", "h": "December: suit against Barnes & Noble", "p": "Aimed at “Express Lane”. The court declined an immediate injunction."},
                        {"year": "2007", "tag": "REEXAM", "h": "Some claims confirmed on reexamination", "p": "The argument over validity heats up again."},
                        {"year": "2017", "tag": "EXPIRED", "h": "The patent expires", "p": "A single click is now a flow anyone can use.", "key": True},
                    ],
                },
            },
            {
                "no": "03",
                "title": "What the patent protected was an order, not code",
                "paras": [
                    "There is no programming language in the claims. Instead they speak of a “customer identifier”, a “stored shipping address”, “stored payment information” and a “single action”. They claim the sequence the customer goes through, not the server code. So a competitor that built the same flow with different technology could still have a problem.",
                    "Every “Buy now” button we press today belongs to this lineage. Now that the patent has expired anyone can use it; but for twenty years Amazon owned “not making you press one more time”. The case shows that an invention need not be a new machine.",
                ],
                "tip": {
                    "label": "Plain terms",
                    "h": "What is a business method patent?",
                    "paras": [
                        "A patent that claims the procedure of a business — how money is made, the order of a transaction, the flow of a screen — is called a business method patent. In the United States, the view took hold in the late 1990s that such a method is patentable when implemented on a computer.",
                        "Korea and Europe are stricter. A purely business method is not patentable; it is allowed only where it is implemented by technical means. The same “1-Click” had a different fate depending on where it was filed.",
                    ],
                },
                "quiz": {
                    "q": "What did the 1-Click patent actually claim?",
                    "opts": [
                        "A particular database engine for storing card numbers",
                        "The sequence in which stored address and payment let an order be completed in one action",
                        "The page design of a shopping cart",
                    ],
                    "correct": 1,
                    "answer": "The answer is <b>B</b>. The claims recite the sequence — customer identifier, stored address, stored payment, single action — rather than any code or hardware. That is why it could read on systems built with entirely different technology.",
                },
            },
        ],
        "note": {
            "after": "02",
            "h": "Claim the sequence of stored state",
            "paras": [
                "Notice what the drafter did with a five-step checkout: the steps were claimed as a sequence of stored state, so the claim reads on any system that keeps the address and the card and finishes in one action, whatever the stack underneath. That breadth is exactly what made the patent controversial — and what the 2007 reexamination narrowed. If you file a flow, expect the examiner to ask which step is the technical one.",
            ],
        },
        "quote": [
            "Inventions do not only come out of machines. Making someone press one fewer button is an invention too.",
            "— Rarasister",
        ],
        "sources": [
            ["US 5,960,411, “Method and system for placing a purchase order via a communications network”", "https://patents.google.com/patent/US5960411A/en", "Filed 12 Sep 1997 / granted 28 Sep 1999, Amazon.com"],
            ["Amazon v. Barnesandnoble.com, court record", "https://www.courtlistener.com/docket/4222359/amazoncom-inc-v-barnesandnoblecom-inc/", "Filed December 1999; injunction denied in 2000"],
            ["USPTO, patent process overview", "https://www.uspto.gov/patents/basics/patent-process-overview", "Requirements for business method patents"],
        ],
        "tail": [
            "So how does a stream decide which quality to send?",
            "Netflix filed a way to keep several copies of a film and calculate, chunk by chunk, whether the rest can arrive without a stall. The next story picks it up.",
        ],
    },

    # ----------------------------------------------------------------- S21
    {
        "id": "s21",
        "no": 21,
        "label": "S21",
        "cat": "Brand secrets",
        "crumb": "Netflix streaming",
        "title": "The Arithmetic That Keeps the Buffer From Running Dry",
        "short": "The arithmetic that keeps the buffer full",
        "deck": "On 24 July 2009 Netflix filed a way to keep the same film in several qualities and to check, chunk after chunk, whether the rest can be delivered to the end. The claim granted in 2015 picks not “the best quality now” but “the quality that survives to the end”.",
        "excerpt": "The quality of a stream is set not by speed but by the time that remains. Netflix’s adaptive streaming patent, filed in 2009.",
        "ptitle": "Adaptive streaming for digital content distribution",
        "inventor": "Anthony Neal Park · Wei Wei",
        "filed": "24 Jul 2009",
        "granted": "21 Apr 2015",
        "minutes": 6,
        "date": "2026-11-27",
        "desc": "Netflix’s adaptive streaming patent US 9,014,545: several copies at different bitrates, the buffer, and a claim that calculates the remaining program.",
        "ogdesc": "The arithmetic that picks a quality that will not stall. Inside Netflix’s 2009 adaptive streaming patent.",
        "byline_src": "USPTO filings · Netflix, Inc. · published streaming material",
        "fig": {
            "img": "us9014545-fig1.png",
            "tag": "FIG. 1",
            "left": "ADAPTIVE STREAMING",
            "alt": "Drawing 1 of US 9,014,545: a content player with a buffer, a content delivery server, and several bitrate versions of the same file (132-1, 132-2, 132-3) connected over a network.",
            "cap": "US 9,014,545 — FIG. 1 (2015). Player and buffer on the left, server on the right. The same title lies there three times over — 132-1, 132-2, 132-3 — different in quality, identical in content.",
            "src": "Original drawing · Google Patents",
            "w": 1237,
            "h": 1300,
            "cardcap": "US 9,014,545 · Adaptive streaming",
        },
        "lede": "Patent 9,014,545, granted on 21 April 2015, is titled “Adaptive streaming for digital content distribution”. It was filed on 24 July 2009 by Anthony Neal Park and Wei Wei, and owned by Netflix. The drawing shows a single film laid out in three qualities, side by side.",
        "acts": [
            {
                "no": "01",
                "title": "The time a DVD took",
                "paras": [
                    "Netflix began as a company that mailed DVDs. The bottleneck in that business was usually delivery: two days to the mailbox, two days back. The wait the customer felt was not the length of the film but the length of the logistics.",
                    "In 2007 the company started sending video over the internet. The wait disappeared and another problem arrived. Connection speed differs from house to house, and within the same house from hour to hour. Send a film in one quality and it is waste on a fast line and a stall on a slow one.",
                    "The answer is to prepare several copies: the same film at a low quality, a high quality, and qualities in between, with the player choosing. The method is now called adaptive streaming. The question was what to base the choice on.",
                ],
            },
            {
                "no": "02",
                "title": "It calculates the time that remains",
                "paras": [
                    "Claim 1 sets out what the player does, in order. First it receives the opening chunk at a lower quality and puts it in the buffer. Then it checks whether chunks remain to be received. The next quality is chosen by one condition: could every remaining chunk be received at that quality without the buffer running dry? If the condition holds, the player steps up, and then chooses again.",
                    "What separates this from a simple speed test is that it is done in advance. Step straight up to the highest quality because the current speed is fast, and when the speed drops a moment later the buffer empties and the picture freezes. The patent treats everything left to play as a single block and asks first whether that block can be carried.",
                    "The drawing shows the structure as it is. The same film is stacked on the server in three qualities; the player has a buffer. Writing “what” rather than “how much” on the arrow between the two boxes is the invention.",
                ],
            },
            {
                "no": "03",
                "title": "The third quality",
                "paras": [
                    "The last sentence of claim 1 is easy to miss and it matters. After stepping up to the second quality, the player selects a third: higher than the first and lower than the second. The system does not climb one rung at a time; it finds the middle again, for the time and the line that remain.",
                    "Because of that, quality moves like a curve and not like a staircase. The viewer hardly notices it going up and down; they only know the picture did not stop. Streaming quality is remembered by the worst moment, not the best.",
                    "The specification names that moment a “buffer underrun”. When the buffer empties, playback stops, and the viewer remembers the moment for a long time. What the patent tries to protect is not the quality but the absence of that moment.",
                ],
                "tip": {
                    "label": "Plain terms",
                    "h": "The buffer and the underrun",
                    "paras": [
                        "A buffer is the queue of data the player has already received. Video arrives in chunks while playback runs more slowly, and the moment arrival falls behind playback and the queue empties is a <b>buffer underrun</b> — the picture freezes.",
                        "Adaptive streaming looks at the length of that queue to set the quality of the next chunk: raise it when the queue is comfortable, lower it when the queue shrinks. This patent differs in that it does not look only at the queue, but calculates whether the whole remainder of the film can be carried at that quality.",
                    ],
                },
                "quiz": {
                    "q": "What does this patent calculate before choosing the quality of the next chunk?",
                    "opts": [
                        "Only the download speed at this instant",
                        "Whether the whole remaining program can be received at that quality without the buffer running dry",
                        "Only whether the viewer’s maximum quality setting is being respected",
                    ],
                    "correct": 1,
                    "answer": "The answer is <b>B</b>. Claim 1 makes it a condition that every remaining chunk can be received and played at that quality. The yardstick is the whole remainder, not the momentary speed.",
                },
            },
            {
                "no": "04",
                "title": "A claim that became the standard",
                "paras": [
                    "The patent was granted in 2015, and continuations kept issuing in the years that followed. The company widened the family from quality alone towards the complexity of the scene: a fast-moving shot and a calm one consume different amounts of data at the same quality.",
                    "Today most internet video travels this way. Video calls do the same arithmetic, and so do live news and game streaming. One service changes the chunk size, another chooses to cut latency further. The skeleton of the calculation is the same.",
                    "Reading the patent document tells you where a standard came from. Standards are not decided suddenly in a meeting room. Someone writes a calculation on paper to remove the moment the screen freezes, and the calculation passes through the world and earns a name.",
                ],
            },
        ],
        "note": {
            "after": "02",
            "h": "Order of steps is the enforceable part",
            "paras": [
                "The claim’s discipline is worth copying. It does not claim “adapt the bitrate”; it recites the order of steps — buffer first, then test the remainder, then step, then reselect — which is what makes it enforceable against systems that reach the same result another way. Broad enough to matter, specific enough to survive. That balance is the whole job.",
            ],
        },
        "quote": [
            "Good quality is remembered not by the sharpest moment but by the blurriest.",
            "— Rarasister",
        ],
        "sources": [
            ["US 9,014,545 B2, “Adaptive streaming for digital content distribution”", "https://patents.google.com/patent/US9014545B2/en", "Filed 24 Jul 2009 / granted 21 Apr 2015, Anthony Neal Park · Wei Wei, Netflix, Inc."],
            ["US 9,769,505 B2 (continuation)", "https://patents.google.com/patent/US9769505B2/en", "A continuation filed in 2015, carrying the same invention forward"],
            ["US 9,930,385 B2, “Variable bit video streams for adaptive streaming”", "https://patents.google.com/patent/US9930385B2/en", "A later Netflix patent widened towards scene complexity"],
        ],
        "tail": [
            "So why is a Starbucks sleeve built around someone else’s patent?",
            "One paper band, eight months of failed negotiation, and a design that had to be different in structure to be different in law. We are back at the beginning — the next story picks it up.",
        ],
    },
]
