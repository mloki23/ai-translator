# Common AI Implementation Traps
## Industry-Specific Warnings for the AI Translator Playbook

> Use the most relevant 3–5 warnings from this library in Section 10 of the playbook.
> Select based on the specific business, industry, and tools recommended.
> Rewrite each in the second person and tailor to the actual tools discussed.

---

## Universal Traps (Applicable to Any Business)

### 1. The Voice Drift Problem
AI writing tools are excellent at drafts, terrible at your voice. If you let AI
write customer emails, social posts, or marketing copy without editing, your
communications will start to sound like every other AI-assisted business. Customers
notice when the tone shifts. Review every AI-generated communication before it goes out,
especially in the first three months. The goal is AI-drafted, human-approved.

### 2. The Over-Automation Trap
Some workflows shouldn't be automated — they're valuable because they're personal.
A handwritten thank-you note from the owner is worth more than an automated email sequence.
A call to check in on a long-term client builds loyalty. Before automating any
customer touchpoint, ask: "Does the personal element of this interaction have value?"
If yes, automate the admin but keep the human moment.

### 3. Pricing-at-Signing vs Pricing-at-Invoice
Tool pricing changes. A tool you subscribe to today at $X/month may be $1.5X in six months.
Always check pricing directly on the vendor's website before signing up, and set a calendar
reminder to review tool costs annually. Several tools in this playbook have changed pricing
significantly in the past 12 months.

### 4. The Integration Promise vs Reality
Tool vendors will tell you that their product "integrates with everything." The reality:
some integrations are deep and reliable; others are one-way data dumps that require manual
cleanup. Before committing to any tool for a core workflow, run a test with your actual data
in the free trial period. Specifically test the integration with your accounting software.
If the integration doesn't work as advertised, find out before you've migrated your data.

### 5. Data You Enter Is Data You Share
Every tool you enter customer, financial, or operational data into is a potential data
exposure point. Read the privacy policy for any AI tool before entering sensitive client data.
Key questions: Where is the data stored (country)? Is it used to train the AI model?
Can you export all your data if you leave? For Australian businesses, the Privacy Act 1988
applies — you remain responsible for how third-party tools handle your customers' personal information.

### 6. The "I'll Do It Later" Tax
Implementing AI tools is not passive. If you sign up for a tool and don't actually configure it
and use it within the first two weeks, you almost certainly never will. Schedule specific setup
time in your calendar before signing up. The Quick Wins section of this playbook exists
specifically to build implementation momentum — start there.

### 7. Don't Implement Two Major Tools Simultaneously
Changing multiple core workflows at once creates confusion — for you, your team, and your
customers. When something breaks (and something will), you won't know which tool caused it.
Follow the 90-day roadmap and implement one major tool at a time. Let each tool stabilise
before adding the next.

### 8. Free Tier Feature Gaps
Free tiers are marketing tools. They're designed to show you the value of the product
without giving you enough to actually rely on it. If a tool's free tier is missing a feature
you need (automation triggers, integrations, analytics), don't try to work around the limit —
you'll waste hours. Either upgrade or choose a different tool.

---

## Industry-Specific Traps

### Hospitality (Cafes, Restaurants, Bars)

**Modern Award Rostering Errors**
AI rostering tools need to be configured with the correct Modern Award classification
for each employee before they produce accurate schedules. The Hospitality Industry
(General) Award has multiple classifications with different penalty rates, overtime
rules, and allowances. An incorrectly configured tool produces schedules that look right
but expose you to underpayment claims. Get an employment lawyer or HR specialist to
verify your award configurations before going live.

**Inventory AI and Your Actual Suppliers**
AI inventory prediction tools are only as good as the data you feed them. If your
POS doesn't accurately capture waste and 86'd items, or if you don't update the system
when a supplier changes, the AI's ordering suggestions will be wrong. Run AI inventory
tools in "suggest only" mode for the first month — don't auto-order anything until
you've validated its accuracy.

**Review Response Automation**
Automating Google Review responses sounds efficient until a customer complains about
food poisoning and gets an automated "Thanks for your feedback! We'd love to see you again!"
reply. Never fully automate review responses. Use AI to draft, human to approve — especially
for any review with 3 stars or below.

**POS Integration Delays**
Not all POS systems have real-time API integrations with accounting software or inventory tools.
Some only sync daily. If your POS is Lightspeed, Square, or an older system, check the
sync frequency before building workflows that assume real-time data.

---

### Trades & Construction

**Quote Liability**
AI-generated quotes can produce confident-sounding numbers that are actually wrong.
If you use AI to draft quotes, always review material costs, labour rates, and
compliance costs yourself before sending. A quote is a legal commitment. An AI
that guesses materials wrong costs you the margin — or the client relationship
when you have to re-quote.

**Compliance Documentation Cannot Be Delegated to AI**
AI can help you draft compliance documents but cannot ensure they meet WHS, electrical
safety, building code, or licensing requirements. Always have compliance documentation
reviewed by the relevant authority or a licensed professional. An AI-generated safe work
method statement (SWMS) that doesn't meet your state's WHS requirements is worthless
— and potentially dangerous.

**Photo and Evidence Management**
AI tools that auto-tag and categorise job site photos are genuinely useful, but don't
rely on them as your only record for insurance or compliance purposes. Keep original,
timestamped photos in a separate backup. Cloud AI tools have had data loss incidents.

**After-Hours Emergency Workflows**
Automating job scheduling and client communication works beautifully during business hours.
It falls apart for emergency calls at 11pm. Make sure your automation has a bypass for
urgent work and that clients can always reach a human for genuine emergencies.

---

### Professional Services (Consulting, Accounting, Legal, Marketing Agencies)

**AI Hallucination in Client Deliverables**
AI writing and research tools can produce confident, detailed, and completely wrong
information — especially for anything that requires up-to-date data, case law,
regulatory guidance, or specific industry statistics. Every AI-generated client deliverable
must be fact-checked by a qualified professional before it is shared. This is especially
critical in regulated industries where incorrect advice creates liability.

**Client Data Confidentiality and Model Training**
Entering client financial data, legal matters, or strategic plans into a public AI tool
(ChatGPT, Claude, Gemini with default settings) may violate your confidentiality obligations
to that client. Read the terms of service for each tool. Most enterprise/team tiers offer
privacy guarantees that default consumer plans don't. For sensitive client work,
use tools with explicit "data not used for training" policies, or run local models.

**Billing Leakage from Automation**
Automating time tracking and invoicing is valuable — but automation can make it easy
to forget to capture billable time that doesn't fit into a standard workflow. Review
your first automated invoice run carefully. Common leakage points: ad-hoc phone calls,
quick email advice, and out-of-scope additions to fixed-fee projects.

**Proposal Automation and Differentiation**
Using AI to generate proposals at speed is efficient. But if your proposals start
sounding like every other firm's proposals — because you're all using the same AI
with the same prompts — you lose the differentiation that wins clients. Build your
firm's IP into the prompt template so your proposals retain your positioning and voice.

---

### Healthcare & Allied Health

**HIPAA/Privacy Act and AI Tools**
Patient data is the most sensitive category of personal information. Any AI tool that
stores, processes, or learns from patient data must comply with Australian Privacy
Act requirements (and HIPAA if you have US patients). Most mainstream AI tools
are NOT compliant for patient data by default. Use healthcare-specific tools like
Cliniko, Nookal, or Halaxy for any patient-facing workflows. Do not enter patient
names or health information into ChatGPT, Canva, or general-purpose AI tools.

**Appointment Reminders and No-Show Rates**
AI-powered appointment reminder systems can dramatically reduce no-shows — but
configure the timing carefully. Sending reminders too early (more than 5 days out)
has lower effectiveness than 24–48 hours. Sending too many reminders is seen as
harassment and increases cancellations. Test the sequence before rolling it out
to your full patient list.

**Clinical Decisions Stay with Clinicians**
AI tools for scheduling, notes, billing, and admin: excellent. AI tools making
or suggesting clinical recommendations: out of scope for this playbook and
potentially illegal without regulatory approval. Keep a clear line between
operational AI (appropriate) and clinical AI (highly regulated).

---

### Retail & E-Commerce

**Inventory Forecasting and Minimum Order Quantities**
AI inventory prediction works well for products with stable demand. It struggles
with fashion, seasonal items, and anything subject to sudden trend changes.
Don't let AI auto-order products with high minimum order quantities or long
lead times without a human review step. The downside of over-ordering illiquid
inventory is much worse than the downside of a brief stockout.

**Chatbot Frustration Threshold**
Website AI chatbots dramatically reduce inbound enquiry load — if they actually
solve the customer's problem. A chatbot that loops, gives wrong answers, or
can't transfer to a human is worse than no chatbot. Always build an escape hatch:
"Would you like to speak to a real person?" should be available within 2 exchanges
at most. Test your chatbot with 20 real customer enquiries before going live.

**Marketplace Policy Compliance**
If you sell on Amazon, eBay, or Etsy, read their AI-generated content policies
before using AI for product descriptions. Several marketplaces now have restrictions
on fully AI-generated listings and require disclosure. Violating these policies can
result in account suspension.

---

### Creative & Marketing Agencies

**Client Approval of AI-Generated Work**
Disclose to clients when you are using AI tools to generate initial drafts or concepts.
Clients have strong opinions about AI use — some embrace it; others consider it
a breach of what they're paying for. Having a clear AI policy in your client contracts
prevents disputes and builds trust.

**Copyright Uncertainty in AI-Generated Images**
The copyright status of AI-generated images remains legally uncertain in Australia
(and globally). Do not use AI-generated images in client work for trademarking,
brand identity, or advertising without legal advice. Use tools that have clear
IP indemnification policies (Adobe Firefly, Canva's licensed content) where possible.

**Prompt Template as Agency IP**
Your prompt templates — the customised prompts that produce your agency's style of
output — are your competitive advantage. Store them securely, restrict access to
current employees, and treat them as trade secrets. Document them in your knowledge
management system (Notion, Confluence) before any key staff member leaves.
