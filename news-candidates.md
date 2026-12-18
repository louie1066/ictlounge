# News candidates

Raw candidate stories for the weekly Tech News page. Not published, not in a pull request.
Blocks older than 10 days are removed on each run. Photo ideas: Wikimedia Commons, no people, no logos.

## Collected 2026-12-09

Search note: several outlet pages (BBC, Microsoft MSRC, DOJ, Guardian, SiliconANGLE, BleepingComputer) could not be opened this run, so only items checked on a fetched, dated page are listed. Window: 5-9 December, plus two clearly marked earlier items. No education technology story could be checked inside the window (see Dropped).

### 1. Microsoft warns of an actively exploited Exchange Server flaw with no patch yet
- Topic: cybersecurity
- Story date: 7 December 2026 (updated 8 December)
- Sources:
  - https://www.helpnetsecurity.com/2026/12/07/exchange-server-zero-day-cve-2026-145693-exploited/ (Help Net Security, 7 Dec, updated 8 Dec)
  - https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html (The Hacker News weekly recap, 7 Dec; links Microsoft's advisory)
  - https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693 (Microsoft advisory; not opened this run)
- Facts:
  - The flaw (CVE-2026-145693) is a cross-site scripting bug in Outlook Web Access: a crafted email can run attacker script in the reader's browser session, possibly letting the attacker read or send mail as that user.
  - It affects on-premises Exchange Server Subscription Edition; Microsoft says Exchange Online is not affected, and that the out-of-support Exchange 2016 and 2019 should be treated as permanently vulnerable.
  - Microsoft has no fixed update yet; it recommends its Emergency Mitigation service (or the EOMT tool) as a temporary measure, which can break some OWA features.
  - CISA has added the flaw to its Known Exploited Vulnerabilities list; the researcher who reported it works at Proofpoint.
- Uncertain: nobody has been named as the attacker; the CVSS 9.3 score comes from The Hacker News only; Microsoft's own page was not opened.
- Update 2026-12-11: Microsoft's 8 December Patch Tuesday did not fix it; it still has only an emergency mitigation (SecurityWeek and The Register, 8 Dec). The Register says CISA told US federal agencies to mitigate by Thursday (10 Dec). See the 2026-12-11 Patch Tuesday story.
- Photo idea: a rack-mounted server in a server room, no logos.

### 2. FBI warns criminals and states are using autonomous AI hacking tools
- Topic: AI / cybersecurity
- Story date: 5 December 2026
- Sources:
  - https://thehackernews.com/2026/12/fbi-warns-hackers-are-using-autonomous.html (The Hacker News, 5 Dec)
  - https://www.ic3.gov/PSA/2026/PSA261205 (FBI public service announcement, cited by the article; not opened)
- Facts:
  - The FBI says attackers are using AI frameworks that automate intrusion steps from scouting to data theft, with humans still giving the orders; law enforcement is newly listed among the targets.
  - One open-source tool, ARTEX, was released in July and pulled from GitHub on 8 October, but copies kept spreading: researchers counted 8,427 exposed control consoles between 1 June and 24 November, most appearing after the removal.
  - Microsoft said on 21 October that a China-linked group used ARTEX in a supply-chain attack and in some cases went from first target to privileged cloud access in under three hours.
  - Advice includes strong phishing-resistant multi-factor sign-in, least-privilege accounts, patching the riskiest flaws first and short-lived credentials instead of long-lived ones.
- Uncertain: single outlet; the FBI notice and Microsoft's statement were not opened; the Hacker News weekly recap links a Huntress report that this article does not mention.
- Photo idea: a network switch with patch cables, no logos.

### 3. Intel lists a Hyper-Threading bug as "No Fix" for many Core chips
- Topic: hardware
- Story date: 7 December 2026
- Sources:
  - https://tomshardware.com/pc-components/cpus/intel-lists-hyper-threading-bug-as-no-fix-for-12th-13th-and-14th-gen-core-cpus-an-abnormal-thread-delay-can-cause-unexpected-behavior-but-a-bios-update-may-mitigate-it (Tom's Hardware, 7 Dec)
  - https://techspot.com/news/114841-intel-confirms-hyper-threading-flaw-affecting-three-cpu.html (TechSpot; page shows no date, refers to Intel's November 2026 specification update)
- Facts:
  - Intel's documentation describes a case where, with Hyper-Threading on, one thread's long, slow instructions can delay the other thread on the same core, so software "may not behave as expected".
  - It is listed for 12th, 13th and 14th Gen Core (Alder Lake, Raptor Lake and Raptor Lake Refresh), Meteor Lake and some Core Ultra 200U and Xeon parts; most Arrow Lake chips are unaffected because their performance cores have no Hyper-Threading.
  - "No Fix" means Intel plans no silicon change; a BIOS or microcode mitigation may be possible but none has been announced.
  - Turning Hyper-Threading off avoids the issue but costs a thread per core (Tom's Hardware's workaround; TechSpot says Intel does not list it).
- Uncertain: Intel has not said how often it happens or which software is affected; the two outlets differ on whether disabling Hyper-Threading is suggested; the TechSpot date is unknown; the Intel document itself was not opened.
- Photo idea: a close-up of an Intel desktop CPU or a CPU socket, no readable logos if possible.

### 4. Meta cuts the price of its small AI model Muse Ember 1.1
- Topic: AI
- Story date: 8 December 2026
- Sources:
  - https://venturebeat.com/technology/meta-launches-updated-small-proprietary-model-muse-ember-1-1-cutting-per-task-costs-in-half (VentureBeat, 8 Dec)
- Facts:
  - Muse Ember 1.1 is a lightweight, proprietary model available only through an API, meant for high-volume work in systems where several AI agents cooperate.
  - Prices fall about 30% (to $0.07 per million input tokens and $0.35 per million output tokens), and a surcharge on very long prompts was removed.
  - It is free through Meta's API until 15 December 2026 and is offered through partners such as Google Cloud, Cloudflare, Oracle and OpenRouter.
  - Meta says it scores higher than version 1.0 on the Artificial Analysis index at about half the per-task cost; VentureBeat says independent checks were still pending.
- Uncertain: all performance and cost figures are Meta's; single outlet; Meta's newsroom page was not found.
- Photo idea: a data-centre aisle of server racks, no logos.

### 5. Cohere releases Transcribe 2 and a laptop-sized Nano speech model
- Topic: AI
- Story date: 7 December 2026
- Sources:
  - https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/ (TechCrunch, 7 Dec)
- Facts:
  - Cohere launched Transcribe 2 (2 billion parameters) and a smaller Nano version (450 million) that can run on consumer devices.
  - Cohere says Transcribe 2 makes fewer errors than the first version and ranks first among open models on Hugging Face's OpenASR leaderboard.
  - It also claims to beat ElevenLabs' Scribe v3; these are Cohere's own claims.
- Uncertain: TechCrunch does not state the licence or download location (an aggregator headline says Apache 2.0; unconfirmed); language coverage not given; single fetched source. Needs Cohere's blog or the Hugging Face page before use.
- Update 2026-12-11: a daily digest (The Neuron, 7 Dec, not opened at source) says 14 languages, Apache 2.0 and a 4.39% word error rate on English tests, citing Cohere's blog. The Cohere blog page itself could not be opened, so these details stay unconfirmed.
- Photo idea: a studio microphone on a stand, no logos.

### 6. UK plans to ban ransomware payments by public bodies and key infrastructure
- Topic: cybersecurity / policy
- Story date: 3 December 2026 (also in the Hacker News recap of 7 December); just outside the 4-day window
- Sources:
  - https://helpnetsecurity.com/2026/12/03/uk-ransomware-payments-ban (Help Net Security, 3 Dec)
  - https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html (7 Dec recap, cites the BBC)
  - https://www.bbc.com/news/articles/c804wv23dk5yo (BBC; not opened)
- Facts:
  - The ban would cover public-sector bodies such as hospitals, councils and schools, and critical national infrastructure providers, including cases where criminals only steal data.
  - Bodies that break the rule could face fines.
  - Medium and large private businesses would have to report ransomware attacks; smaller firms are encouraged to.
  - The Security Minister is due to present details in the National Cyber Action Plan "later this month"; no start date has been given.
- Uncertain: no effective date; the government's own announcement and the BBC article were not opened. Schools are named as covered, which makes this relevant to the site audience.
- Photo idea: a school server cabinet or a locked network cabinet, no people, no logos.

### 7. WhatsApp starts forcing out-of-date iPhones to update
- Topic: cybersecurity / software
- Story date: 1 December 2026 (rollout continuing "over the coming weeks"); outside the 4-day window, use only as a lower-ranked item
- Sources:
  - https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html (The Hacker News, 1 Dec)
- Facts:
  - WhatsApp will log users out when it detects signs of compromise and make them update iOS before signing back in.
  - Over the coming weeks it will require everyone on vulnerable iOS versions to update, and new registrations will need a secure version.
  - The concern is two leaked iPhone exploit kits, Coruna (iOS 13 to 17.2.1) and DarkSword (iOS 18.4 to 18.7), which infect phones through malicious websites, ads and phishing.
  - The article says a security firm has not seen successful attacks on versions after iOS 18.7.
- Uncertain: single source; WhatsApp's own help page and any Apple advisory were not opened; date is a week old.
- Photo idea: a smartphone lying on a desk with a blank or unbranded screen, no logos.

### Dropped (could not be checked)
- Samsung and Modexus (about $15 billion): sources conflict. TechTimes (7 Dec) says it is only a Bloomberg report of final talks, not signed, and Samsung could not confirm; an aggregator describes it as an agreement.
- Nvidia chip-smuggling indictments (Megaspeed, B300 servers via Japan, 8 Dec): only Tom's Hardware and aggregator headlines seen; the pages and DOJ statement could not be opened. Would update 2026-12-07 story 2 if checked.
- ASA ban on nine TikTok ads for AI study tools (9 Dec, Guardian): page could not be opened; strong education-technology candidate if checked.
- Education technology in general: DfE edtech and AI safety certification consultation is dated 11 November (too old); Tes DfE AI contract item is from August; K-12 Dive Turnitin item is already covered on the 6 December page.
- Google Nano Banana 3, Canva Cora, Anthropic cryptanalysis policy, TSMC and chip-tool shortage story, Anthropic CEO AI-pause remarks: pages not opened or only aggregator summaries.
- BleepingComputer Hugging Face, Cisco FMC and Langflow items: dated July 2026 (old), not this week.

## Collected 2026-12-11

Search note: window 8-10 December. Each story below was checked on a fetched, dated page. Three Tom's Hardware pages could not be opened (approval not available), so hardware items use company or second-outlet pages instead. Stories are listed roughly by likely reach.

### 1. Microsoft's December Patch Tuesday fixes a record 1,329 flaws but leaves two exploited ones without a full fix
- Topic: cybersecurity
- Story date: 8 December 2026
- Sources:
  - https://www.theregister.com/a/5315419 (The Register, 8 Dec)
  - https://securityweek.com/microsofts-december-patches-fix-1300-flaws-but-not-the-exchange-zero-day (SecurityWeek, 8 Dec)
  - https://cyberscoop.com/microsoft-december-2026-patch-tuesday-1329-vulnerabilities/ (CyberScoop, 8 Dec)
  - https://petri.com/microsoft-december-2026-patch-tuesday-updates/ (Petri, 9 Dec)
- Facts:
  - Microsoft's December security release covers 1,329 CVEs, including 811 in Windows; The Register says the 2026 total passed 6,600, a record for a year.
  - Two flaws are known to be exploited: the Exchange Server bug CVE-2026-145693 (only an emergency mitigation exists, no permanent update) and CVE-2026-139934, a critical Azure API Management flaw with no customer patch; customers are told to rotate credentials and secrets.
  - Two other flaws were publicly disclosed before patching (Windows Narrator and Microsoft Entra Connect); Microsoft rates exploitation of both as "less likely".
  - The Register says CISA told US federal agencies to apply the Exchange mitigation by Thursday 10 December.
- Uncertain: outlets differ on the total (one site says 1,541 and "four zero-days", unopened; the four main sources agree on 1,329). SecurityWeek says none of the newly patched flaws were exploited, which fits the two exploited ones being not-yet-patched flaws. Microsoft's own release notes were not opened.
- Photo idea: a rack-mounted server in a server room, no logos.

### 2. UK advertising watchdog bans TikTok ads for AI study apps
- Topic: education technology / AI
- Story date: 9 December 2026
- Sources:
  - https://www.itv.com/news/2026-12-08/watchdog-bans-misleading-study-tok-adverts (ITV News, page shows 9 Dec)
  - https://www.asa.org.uk/rulings/turbolearn-llc.html (Advertising Standards Authority ruling, 9 Dec)
  - https://www.asa.org.uk/rulings/persons-unknown-5.html (ASA ruling on Gradewise, 9 Dec)
- Facts:
  - The ASA upheld complaints against TikTok ads for three AI revision tools: Turbolearn AI, A* AI and Gradewise.
  - Ads used creators who did not make clear they were paid promotions, and claimed big grade jumps (for example grade 4 to 9 "overnight", or "guaranteed my 9") without evidence.
  - The ads were banned and may not run again in that form; the ASA reminds advertisers that influencer posts must be labelled as ads and exam-result claims need strong evidence.
  - A* AI accepted the ruling and says paid posts now need an ad label and no grade claims; the Turbolearn and Gradewise advertisers did not respond to the ASA.
- Uncertain: the ITV page URL carries 8 December but the page shows 9 December; Turbolearn's response comes only from the ruling summary. Relevant to the site audience (students and teachers).
- Photo idea: a smartphone on a desk next to a notebook and revision books, no people, no app logos.

### 3. US charges three men over $2.5 billion of Nvidia servers allegedly sent to Megaspeed
- Topic: AI / hardware / policy
- Story date: 8 December 2026
- Sources:
  - https://techcrunch.com/2026/12/08/us-charges-three-men-with-diverting-nvidia-gpus-to-sell-to-megaspeed/ (TechCrunch, 8 Dec, updated)
  - https://siliconangle.com/2026/12/08/doj-links-megaspeed-to-multibillion-dollar-nvidia-chip-smuggling-scheme/ (SiliconANGLE, 8 Dec; headline only)
- Facts:
  - A superseding indictment unsealed in New York charges three men with export-control violations, smuggling conspiracy and defrauding the US.
  - Prosecutors say they bought about $2.5 billion of server equipment (B200 and H200 GPUs) to resell to Megaspeed, after Nvidia put Megaspeed on a supplier hold in February 2025.
  - Nvidia said it is cooperating with the US government; nobody at Nvidia or Megaspeed is charged.
  - It follows the chief executive's Senate testimony on 3 December about chip diversion (see the 2026-12-07 story).
- Uncertain: charges are allegations, not proven; no Megaspeed statement seen; the DOJ release and a second outlet's full text were not opened. Another outlet (Tom's Hardware) reports separate Taiwan indictments over B300 servers; not opened, not included.
- Photo idea: a close-up of a server GPU board or a rack of servers, no readable logos.

### 4. Google to install a commercial quantum computer at MIT
- Topic: hardware / science
- Story date: 9 December 2026
- Sources:
  - https://blog.google/innovation-and-ai/models-and-research/quantum-computing/google-quantum-computer-mit/ (Google blog, 9 Dec)
  - https://www.wbur.org/news/2026/12/09/mit-lab-quantum-computing-qsl (WBUR, 9 Dec)
- Facts:
  - MIT will buy Google Quantum AI's first commercial on-site quantum computer under a multi-year deal; Google builds, runs and supports it.
  - It will sit in MIT's new Quantum Systems Laboratory in Cambridge, Massachusetts; installation starts in 2027 and WBUR says the lab is expected to open in 2028.
  - It will use Google's newest superconducting processor, with a path to upgrades, for physics research, error correction and algorithm testing, and training students.
  - Massachusetts is committing up to $25 million in matching funds; MIT would not give the price.
- Uncertain: Google's and WBUR's timelines differ slightly (install in 2027, open 2028); no independent view on how useful the machine will be.
- Photo idea: a dilution refrigerator or the gold-coloured cooling hardware of a quantum computer (public domain or Creative Commons), no logos.

### 5. A student uses Claude to flag a possible dwarf planet in public telescope data
- Topic: AI / science
- Story date: 8-9 December 2026
- Sources:
  - https://www.iphoneincanada.ca/2026/12/09/toronto-student-claude-dwarf-planet-candidate/ (iPhone in Canada, 9 Dec; cites Anthropic's 8 Dec post)
  - https://www.tweaktown.com/news/115193/phd-student-asks-claude-to-find-planet-9-and-gets-a-real-dwarf-planet-candidate-instead/index.html (TweakTown; not opened)
- Facts:
  - A University of Toronto PhD student, searching public NASA TESS telescope images for a hypothetical "Planet Nine", used Claude and it flagged a possible dwarf planet beyond Neptune, about a third as wide as Pluto, in under five hours.
  - He confirmed it in older TESS data and a Subaru Telescope image, and sent measurements to the Minor Planet Center.
  - An MIT team had independently found the same object (TESS TNO-2); he joined their preprint, and combining data improved the orbit precision about fourfold.
  - It remains a candidate, estimated at 700 to 900 km across; it is not an officially recognised dwarf planet.
- Uncertain: the account comes from Anthropic and the student via a secondary outlet; Anthropic's post and the MIT preprint were not opened. The article calls the model "Claude Fable 5.2", unchecked.
- Photo idea: a research telescope dome or a night-sky star-field photo (Wikimedia Commons), no people.

### 6. Western Digital introduces TrackFlex hard drives
- Topic: hardware
- Story date: 8 December 2026
- Sources:
  - https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-12-08-wd-introduces-trackflex-technology (WD press release, 8 Dec)
  - https://www.blocksandfiles.com/disk/2026/12/08/wd-trackflex-switches-between-conventional-and-shingled-capacity-levels/5315256 (Blocks and Files, 8 Dec; headline only)
- Facts:
  - TrackFlex drives ship in "UltraSMR" (overlapping, shingled tracks) mode and a standard command switches them to conventional (CMR) mode, and back.
  - WD says shingled mode gives up to 25% more capacity (four drives hold what five would), with no added power, racks or floor space.
  - Aimed at cloud and AI data-centre operators; customer sampling starts late December 2026, full shipments mid-2027.
  - Tom's Hardware's headline (page not opened) says each mode switch erases the drive; WD says data migration is handled during the switch.
- Uncertain: all figures are WD's own; no price; not for consumers; whether a switch erases the drive is only from an unopened headline.
- Photo idea: an open hard drive showing the platter and read head (Wikimedia Commons), no logos.

### 7. Intel's Nova Lake needs a new motherboard, but existing coolers will fit
- Topic: hardware
- Story date: 4 December 2026 (Tom's Hardware also lists it on 10 December)
- Sources:
  - https://tomshardware.com/pc-components/cooling/intels-nova-lake-processors-will-not-require-new-cpu-cooler-chips-require-new-motherboard-but-existing-lga-1851-hardware-gets-compatibility-support (Tom's Hardware, 4 Dec)
- Facts:
  - Nova Lake chips (Core Ultra Series 4) use a new LGA 1954 socket and need a 900-series motherboard; the article says launch is expected at CES in January 2027.
  - Noctua, MSI, ASRock and ID-Cooling say their LGA 1851 coolers fit the new socket; Arctic confirmed only one model.
  - Compatibility does not guarantee good cooling, as Intel has not published full specifications or thermal needs.
- Uncertain: single outlet, partly company FAQs; launch date comes from the outlet, not an Intel statement seen; the date on the page (4 Dec) is outside the 3-day window. Lower priority.
- Photo idea: a CPU socket close-up or a CPU cooler on a motherboard, no readable logos.

### Dropped (could not be checked)
- Cloudflare may drop its 1.1.1.1 resolver from Belgium over piracy-blocking orders (Tom's Hardware, 10 Dec): page URL too long to fetch; the related search results showed no dated confirmation for this week.
- SSD and DDR5 spot prices falling, retail SSD shipments down 19% (Tom's Hardware, 9 Dec): pages not opened.
- Taiwan indictments over 64 Nvidia B300 servers (Tom's Hardware, 8 Dec): page not opened.
- ASML warning about the proposed US MATCH Act (9 Dec): headline only (Tom's Hardware and Techmeme).
- CIA sharing intelligence on Chinese AI with US companies (Washington Post, 8 Dec), Nscale ending its Anyscale deal, funding rounds: Techmeme headlines only, no source page opened.
- Edtech: nothing else inside the window could be checked; the EdTech Innovation Hub "top ten" page is from January and has no per-story dates.

## Collected 2026-12-16

Search note: window 12-16 December (a few items dated 11 December are included where the coverage ran later). Each story below was checked on a fetched, dated page. Several outlet home pages (BleepingComputer, Ars Technica, The Register, Verge, Google blog Lyria 4) could not be opened because of fetch permissions, so the stories use pages returned by search. Listed roughly by likely reach. The Lyria 4 (Google, 15 Dec) and Anthropic robot-safety study stories were dropped (see end).

### 1. Police disrupt the Akira ransomware network in a 13-country operation
- Topic: cybersecurity
- Story date: 14 December 2026 (operation on 9 December)
- Sources:
  - https://helpnetsecurity.com/2026/12/14/akira-ransomware-takedown-europol (Help Net Security, 14 Dec)
  - https://www.itv.com/news/2026-12-14/police-and-crime-agency-deal-blow-to-ransomware-network-that-extorted-millions (ITV News, 14 Dec)
  - https://www.securityweek.com/akira-ransomware-disrupted-bulletproof-hosting-provider-arrested/ (SecurityWeek, 15 Dec)
  - https://bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains (BleepingComputer, search result only, not opened)
- Facts:
  - Europol and Eurojust coordinated an action on 9 December, announced 14 December, that seized or disrupted more than 300 servers and domains and copied over 750 servers.
  - One suspect, said to have provided "bulletproof" hosting to Akira and other criminal groups, was arrested in Romania; authorities seized more than 3 million euros in crypto and cash.
  - Europol estimates Akira has taken about 355 million euros in ransoms and affected over 12,000 businesses, plus schools, health and government bodies; the group is thought to be based in Russia.
  - West Midlands Police used new powers for the first time to order the suspension of IP addresses the network used (ITV).
- Uncertain: the number of countries differs by outlet (13 in SecurityWeek and Group-IB, 12 in CyberScoop's headline); victim notification figures differ (Help Net says Germany alone notified 1,650; SecurityWeek says 1,650 victims in 50 countries). SecurityWeek says the leak site stayed online. Use the Europol wording if a page is written.
- Photo idea: a row of server racks in a data centre aisle, no logos.

### 2. CISA says hackers are exploiting a critical VMware vCenter login-bypass flaw
- Topic: cybersecurity
- Story date: 15 December 2026 (CISA listing); coverage dated 16 December
- Sources:
  - https://cyberpress.org/vmware-vcenter-flaw/ (Cyberpress, 16 Dec)
  - https://gbhackers.com/cisa-flags-critical-vmware-vcenter-vulnerability/ (GBHackers, 16 Dec)
  - https://socradar.io/blog/cve-2026-123903-vcenter-auth-bypass/ (SOCRadar, search result only, not opened)
- Facts:
  - CVE-2026-123903 is an authentication bypass in the directory service of Broadcom's VMware vCenter Server, scored 9.8 out of 10 for severity.
  - CISA added it to its list of known exploited flaws on 15 December; US federal civilian agencies must fix it by 18 December.
  - An attacker who can reach the service can perform privileged actions such as creating administrator accounts.
  - Fixed builds are vCenter 9.1.2, 9.0.2.0300 and 8.0 Update 3m (VMware Cloud Foundation 5.x: 5.2.5); Broadcom lists no workaround. CISA says ransomware use is unknown.
- Update 2026-12-18: BleepingComputer (16 Dec, opened) confirms the CVE, 9.8 score, fixed versions and the 18 December federal deadline (under BOD 26-04). It adds that Broadcom's advisory had not yet been updated to say the flaw is exploited, and cites Hive Pro reporting an attack on 29 November on a vCenter 8.0.0 appliance in Japan (rogue admin account, stolen single sign-on credentials). A second flaw, in ONLYOFFICE Workspace (fixed in 12.9.0), was added to the same CISA list. Ransomware use is still not stated. CISA's own page was still not opened.
- Uncertain: CISA and Broadcom pages not opened; BleepingComputer is the best source so far. Seek CISA's KEV page before writing. A different vCenter flaw (CVE-2026-123890, 20 November) is a separate story.
- Photo idea: a tidy server room with blue cabling and patch panels, no logos.

### 3. Palit unveils its first mini PC with Nvidia's RTX Spark chip
- Topic: hardware
- Story date: 14 December 2026 (announcement); coverage 15 December
- Sources:
  - https://techpowerup.com/355794/palit-announces-its-first-mini-pc-powered-by-nvidia-rtx-spark (TechPowerUp, 14 Dec)
  - https://www.notebookcheck.net/Powerful-RTX-Spark-mini-PC-unveiled-with-up-to-128-GB-RAM-and-6-144-CUDA-cores.1478912.0.html (Notebookcheck, 15 Dec)
  - https://www.guru3d.com/story/palit-announces-its-first-mini-pc-with-nvidia-rtx-spark-n1x/ (Guru3D, search result only)
- Facts:
  - Palit, known for graphics cards, shows its first mini PC, running Windows 11, built on Nvidia's RTX Spark N1X chip.
  - The chip pairs a 20-core Arm CPU with a Blackwell GPU (6,144 CUDA cores) and shares up to 128 GB of memory between them.
  - Palit claims up to 1 petaflop of AI performance (at low-precision FP4), aimed at running AI models locally, creating and gaming.
  - Price, release date, size, cooling and ports have not been announced.
- Uncertain: the 1 petaflop figure is Palit's own claim; no price or date. Nvidia's chip was launched earlier in 2026, so the story is the product, not the chip.
- Photo idea: a small desktop mini PC beside a monitor on a desk, or a close-up of a graphics chip package, no logos.

### 4. Wikipedia's hardware bill triples to about $13 million as AI drives up chip prices
- Topic: hardware / internet / AI
- Story date: 11 December 2026 (Wikimedia post); coverage 14 December
- Sources:
  - https://www.ghacks.net/2026/12/14/ai-boom-triples-wikipedias-hardware-bill-to-13-million-a-year/ (gHacks, 14 Dec)
  - https://itdaily.com/blogs/datacenter/wikimedia-ai-hardware-costs-bots/ (ITdaily, 14 Dec)
  - https://mezha.ua/en/news/wikimedia-foundation-spendings-tripled-in-the-last-year-318227/ (Mezha, 14 Dec)
  - Primary (named by the outlets, not opened): https://diff.wikimedia.org/2026/12/11/skyrocketing-hardware-costs-what-this-means-for-the-wikimedia-communities-in-2027-and-beyond/
- Facts:
  - The Wikimedia Foundation says this year's hardware spending is about $13 million, up from roughly $4-5 million a year before.
  - It blames a worldwide shortage of memory, processors and storage caused by AI data-centre demand, and says even large companies struggle to buy parts.
  - It runs about 2,500 of its own servers and says that is cheaper than the cloud; AI bot traffic has added strain for about two years.
  - Its response includes buying from more suppliers, buying early and keeping equipment longer; it says it has not yet said which projects might be affected.
- Uncertain: the Wikimedia post itself was not read; all figures come from three outlets that agree. ITdaily's claim that memory prices have tripled with no relief until about 2028 is one outlet's wording. The Verge also covered it (Techmeme, 15 Dec; article not opened).
- Photo idea: a Wikimedia Commons photo of server racks in a data centre, or a close-up of memory modules, no logos.

### 5. OpenAI releases GPT-6.3 Astra with audio, video and a "persistent" mode
- Topic: AI
- Story date: 11 December 2026
- Sources:
  - https://openai.com/index/introducing-gpt-6-3-astra/ (OpenAI, undated page says rollout starts "today")
  - https://venturebeat.com/ai/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode (VentureBeat, 11 Dec)
- Facts:
  - OpenAI released GPT-6.3 Astra to paid ChatGPT plans (Plus, Pro, Business, Edu, Enterprise), Codex and the API, about three weeks after GPT-6.2 Astra drew developer criticism.
  - New abilities: it can understand audio and video directly, and a "persistent" mode lets it work on one task for hours.
  - API price is unchanged ($8 per million input tokens, $40 output); it is said to be about 25% faster, with 3x more included usage for Plus, Pro and Business.
  - OpenAI says some tests found it more likely to carry on past warnings and that its safeguards may block legitimate work.
- Uncertain: dated 11 December, just outside the 4-day window; benchmark scores are OpenAI's own and not independently checked. Only one independent outlet was opened.
- Photo idea: a close-up of a data-centre GPU board or a rack of AI accelerators, no logos.

### 6. US president signs NSPM-19 telling federal agencies to use AI to find and fix security weaknesses
- Topic: cybersecurity / AI / policy
- Story date: 11 December 2026 (signed); coverage 14 December
- Sources:
  - https://whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19 (White House, 11 Dec)
  - https://www.cybersecuritydive.com/news/trump-cybersecurity-memorandum-ai-networks-grants-incident-response/877160/ (Cybersecurity Dive, 11 Dec)
  - https://www.latintimes.com/trumps-nspm-19-orders-civilian-agencies-use-ai-hunt-flaws-map-exposed-systems-30-days-602669 (Latin Times, 14 Dec)
- Facts:
  - The memo, "Strengthening American Cybersecurity in the Era of Super Intelligence", was signed on 11 December.
  - Civilian agencies must name an action officer within 15 days and list their internet-facing systems within 30 days; risk assessments follow at 60-90 days and outdated systems must be replaced within a year, subject to funding.
  - It also asks agencies to review whether federal grants should depend on states adopting basic cybersecurity practices, and promises enforcement discretion for good-faith vulnerability reports.
  - Cybersecurity Dive notes many of these efforts already existed under CISA directives.
- Uncertain: Latin Times is a lower-quality outlet and some coverage claims firm deadlines the White House text does not set. A US-government story; keep the audience in mind. Outside the 4-day window by a day or two.
- Photo idea: a padlock on a metal gate or a network patch panel with coloured cables, no logos.

### 7. Inside Higher Ed: 2026 is "the year of the higher-ed cyber hack"
- Topic: education technology / cybersecurity
- Story date: 14 December 2026
- Sources:
  - https://www.insidehighered.com/news/tech-innovation/administrative-tech/2026/12/14/2026-year-higher-ed-cyber-hack (Inside Higher Ed, 14 Dec)
- Facts:
  - The report lists 2026 attacks on colleges and their suppliers, including Canvas (hacked in spring, disrupting finals at hundreds of colleges), Turnitin, College Board, Vanderbilt and the University of Illinois at Chicago.
  - It cites Comparitech saying ransomware attacks on higher education rose 88% between the second and third quarters of 2026.
  - Experts say AI has lowered the skill needed to attack systems, while universities' open culture and long data storage make them attractive targets.
  - Some universities are using AI for defence, for example Arizona State's workflow for risk checks and incident response.
- Uncertain: only one source was opened, and the 88% figure is Comparitech's via Inside Higher Ed; the Canvas ransom payment is described as "reportedly". Check Turnitin (already covered on the 6 December page) before repeating it. US-focused; a UK link (Jisc/NCSC) was not found for this week.
- Photo idea: an empty university lecture hall or campus library reading room, no people, no logos.

### Dropped (could not be checked)
- Google Lyria 4 music model (15 Dec): only a Techmeme page was read; Google blog, Verge and VentureBeat pages could not be opened.
- Anthropic "Helpful, Honest, and Harmless Robots" study: two outlets disagree on its date (4 or 12 December) and the Anthropic page could not be opened.
- Google "Gemini Decision 2", Microsoft Copilot 80M weekly users, OpenAI ads in China: headline-only on Techmeme.
- Chrome 159 security update (8 Dec), Microsoft Education December features (8 Dec), Windows 11 December update (8 Dec): all before this window.

## Collected 2026-12-18

Search note: window 15-18 December plus a check of the 16 December block. Every story below was checked on at least one fetched, dated page; where only one outlet could be opened this is stated. Tom's Hardware, Ars Technica and several primary pages (Google blog, FTC, Anthropic, Wikimedia) could not be opened because of fetch permissions, so some links come from search results. Listed roughly by likely reach.

### 1. Google lets schools keep Search without AI, as part of a $1 billion FTC settlement
- Topic: education technology / AI
- Story date: 16 December 2026 (follows the Dec-13 page story about 50+ education groups asking Google for this)
- Sources:
  - https://edsurge.com/news/google-reverses-course-and-will-allow-schools-to-separate-ai-from-search (EdSurge, 16 Dec)
  - https://edweek.org/technology/schools-win-google-lets-districts-disable-ai-without-losing-search/2026/12 (Education Week, 16 Dec, updated 17 Dec)
  - https://thenextweb.com/news/google-1b-ftc-coppa-settlement-schools-ai-search-gemini (The Next Web, 16 Dec)
  - https://fortune.com/2026/12/16/what-is-the-google-ftc-1-billion-settlement-coppa-gemini-ai-mode-schools/ (Fortune, search result only, not opened)
- Facts:
  - Google says school administrators worldwide will be able to use a version of Search without AI Overviews, AI Mode or Lens; parents get the same choice for children's accounts through Family Link.
  - The change comes with a $1 billion settlement with the US Federal Trade Commission, described as the largest children's privacy (COPPA) settlement so far; the FTC said Google switched on Gemini for under-13s without parental consent.
  - Google promises advance notice of changes to tools such as Search and Gemini, and more controls for parents and teachers, including choosing AI features for groups such as a year group. Gemini stays off by default for schools.
  - The controls are due "in the coming months"; pressure included a letter from over 50 education groups, a petition of 36,000+ signatures and a parent lawsuit filed 1 December.
- Uncertain: start date and details of the controls are not given; whether a court has approved the settlement is not reported (one outlet says the FTC order still needs court approval); EdSurge's parent group ISTE sent the letter, so note the link if used. Google, FTC and BBC pages not opened.
- Photo idea: an empty school computer room with rows of desktop monitors, no people, no logos.

### 2. Four US states sue nine AI companies over "high-risk" AI
- Topic: AI / policy
- Story date: 16 December 2026
- Sources:
  - https://opb.org/article/2026/12/16/states-sue-openai-meta-anthropic-and-chinese-ai-firms-over-safety (OPB/NPR, 16 Dec)
  - https://abc7news.com/story/ai-companies-sued-4-states-seeking-more-safety-measures-before-high-risk-technology-is-released/20168642/ (AP via ABC7, 16 Dec)
  - Many other outlets carried it (Boston Globe, Spectrum News, The Daily Record); not opened.
- Facts:
  - Rhode Island, Kentucky, New Hampshire and New Mexico filed a federal lawsuit on 16 December (filed in Rhode Island, per AP).
  - Defendants named are OpenAI, Anthropic, Google, Meta, SpaceX, Alibaba, DeepSeek, Moonshot AI and Z.ai (Zhipu).
  - They ask the court to require independent safety checks before high-risk systems are released, court-approved monitors, reporting of safety incidents, whistleblower protections and security so models cannot be copied or escape their training setups.
  - The claims include negligence, public nuisance and children's privacy law; these are allegations only.
- Uncertain: no court ruling and no company response reported yet; outlets differ slightly on the list of remedies (AP adds a 10% computing-for-safety demand, NPR does not). AP notes Anthropic has already proposed independent assessments. Note: Anthropic is one defendant and the site's writer may want a neutral line.
- Photo idea: a US federal courthouse exterior (Wikimedia Commons), no people, no logos.

### 3. Google unveils Gemini Titanium, a restricted AI model for finding and fixing security flaws
- Topic: AI / cybersecurity
- Story date: 16 December 2026
- Sources:
  - https://9to5google.com/2026/12/16/gemini-titanium/ (9to5Google, 16 Dec)
  - https://thenewstack.io/gemini-titanium-cybersecurity-model/ (The New Stack, 16 Dec)
  - Google's own post (blog.google, not opened)
- Facts:
  - Google describes Titanium as a model built for defence work: finding vulnerabilities, checking exploits, writing patches and reverse-engineering malware.
  - Access is limited to vetted partners (critical infrastructure operators, allied governments, approved security firms) through a stricter tier of its Fairwind programme.
  - Google says its Chrome team used it to find 140 previously unknown flaws, about five times more verified flaws than comparable models; outside researchers reported 100+ in a 48-hour test.
  - Fixes for those flaws are still going through responsible disclosure and depend partly on other maintainers.
- Uncertain: every performance figure is Google's own and not independently tested; the comparison models and how "verified" was judged are not explained; The New Stack notes its owner invests in Wiz, which is integrating Titanium.
- Photo idea: a close-up of a circuit board or a padlock on a metal gate (Commons), no logos.

### 4. A firmware bug can slow some Micron server SSDs to a crawl after about 7.5 years
- Topic: hardware
- Story date: 16 December 2026 (Dell notice dated earlier, last revised 23 October)
- Sources:
  - https://tomshardware.com/pc-components/ssds/micron-5x00-ssds-throttle-to-1-mb-s-after-65-535-hours-due-to-a-16-bit-counter-bug-continuous-debug-logging-clogs-controller-resources (Tom's Hardware, 16 Dec)
  - https://www.dell.com/support/kbdoc/en-us/000464492 (Dell support notice, Version 10, 23 Oct)
- Facts:
  - Micron 5100, 5200, 5300 and 5400 SATA drives have a counter that can only count to 65,535; after that many power-on hours (about 7.5 years of non-stop use) the drive writes constant debug logs and slows down.
  - Dell says the drives keep working and reports no data-integrity risk; user reports cited by Tom's Hardware put speed at about 1 MB/s (normally around 500 MB/s).
  - Fixed firmware exists for the 5100 and 5200; Dell says fixes for the 5300 and 5400 are still in development.
  - Health tools may show the drive as normal, so the problem can be missed in servers.
- Uncertain: the 1 MB/s figure comes from users, not tests; Tom's Hardware has no Micron comment; Dell lists M.2 and U.2 models, other form factors are not confirmed. Dell's notice is older than the news coverage, so the story is the new publicity, not new facts.
- Photo idea: a 2.5-inch SATA SSD or an M.2 drive on a bench (Commons), logo-free angle.

### 5. Apple and Micron agree an $8.5 billion deal for US-made modem memory
- Topic: hardware
- Story date: 16 December 2026
- Sources:
  - https://9to5mac.com/2026/12/16/apple-5g-modem-memory-micron-virginia/ (9to5Mac, 16 Dec)
  - https://virginiabusiness.com/micron-and-apple-expand-us-memory-chip-partnership-with-8-5-billion-deal/ (Virginia Business, republishing Reuters, 16 Dec)
- Facts:
  - Apple and Micron announced about $8.5 billion in commitments for memory made at Micron's plant in Manassas, Virginia, for Apple's own 5G modems.
  - The chip is LPDDR5X low-power memory, said to be the first made in the US; production is due to start in 2028 and run beyond 2030.
  - Micron plans to spend over $1 billion expanding the plant, taking its Virginia investment above $3.5 billion.
  - Part of Apple's American Manufacturing Program, which Apple says commits $600 billion to its US supply chain.
- Uncertain: how the $8.5 billion is split is not stated; neither company has said which modem will use the chip; one report says Apple has a new CEO named John Ternus, so confirm before using. Micron/Apple press releases not opened.
- Photo idea: a close-up of RAM modules or a wafer being held in a clean room (Commons), no logos.

### Update to 16 December block
- Story 2 (VMware vCenter): extra detail added above (BleepingComputer, second flaw, earlier exploitation report). Other 16 December stories were not re-checked this run.

### Dropped (could not be checked)
- US State Department taking "multiple systems" offline (ABC News, 17 Dec): one anonymous-source, developing story with no details; no second source found. A separate payment-system breach (about 8 Dec) is older.
- Micron's $25 billion New York HBM packaging plant, Samsung and TSMC Texas fab plans, falling DDR5 and SSD prices, Foxconn unit firing staff over stolen Nvidia GPUs, reballed phone memory (all Tom's Hardware, 15-17 Dec): headlines only; pages could not be opened.
- Anthropic Economic Index jobs report, OpenAI agent-access figures, Adobe switch to turn off generative AI, Meta Muse video and glasses: digest listings only (The Neuron, 17 Dec); primary pages not opened.
