---
name: "v2-cover-letter"
description: "Write an Upwork cover letter in a warm, personal voice: greeting by name, portfolio cases first, a line showing you read the brief, an approach matched to the project type with process proof, and a preliminary price tied to that approach. Use for any Upwork job post, bid or application."
---

# Cover letter V2

A cover letter that feels personal from the first line, shows the closest work, proposes
a first step that fits the type of project, proves that step with past work and explains
the preliminary price through that approach. It ends with a short call invite.

Works offline: the portfolio and case studies ship with this skill in `references/`. No Notion connector is needed.

## Output order

1. **Briefing for Denis** (not part of the letter): who the client is, what they
   essentially want, what the project is about, what to pay special attention to and
   which card to play.
2. **The letter.** It never asks the client anything.
3. **Questions for the client**, as a separate block after the letter (see section 11).
4. **Notes after the letter** only when something needs Denis's action (a placeholder
   link, a claim to confirm, a price to check, an INVENTED process example, a client who
   must approve sharing their work).

## Before writing

1. Read the whole job post and every screening question.
2. If a company, site or name is given, look it up. Use only what you actually saw.
3. Classify the job by type (see Approach): design-led, development-led, redesign and
   improvement, or migration. A job can mix types; lead with the dominant one.
4. Pick the signature (see Signatures). Ask only if it is genuinely unclear.
5. Run the portfolio selection pass.

## Signatures

| Signature | When | GitHub |
|---|---|---|
| Polina | Default. Design-led and full-cycle work | Ask which account to use for code cases |
| Andrew | Backend, API, plugin or development-only work | https://github.com/andrewpuzyrevichG |
| Yulia | Clients who came through the Yulia profile | https://github.com/yuliakolyada624 |
| Any other name | Only when Denis names it | Ask |

## Letter structure

### 1. Required start word
If the post asks you to start with a word ("Oak", "Skopje"), put it alone on the first line.

### 2. Opener (lead with the projects)
- Greeting with the client's name when the post gives one, otherwise the company:
  "Greetings, Mr [Name]✋" / "Hi [Company] team! ✋"
- Then go straight to the work in one sentence that names the theme the cases share,
  tied to the client's situation: "Let me start with a few calm, premium Shopify
  stores I've designed and built for home and lifestyle brands where the goal was to
  make people trust a brand they've just met :)"
- No personal line and no bridge before the cases. The cases come right after this
  sentence.

### 3. Portfolio, 2–4 cases
- Closest match first.
- Format:
  `⚡️ [Project]. [Who the business is, what we worked out together, what I did and what it achieved.]`
  then the links on their own lines.
- When the post asks why you're proud of a project, end the case with
  "I'm proud of it because…" in one short reason.
- For redesigns, show before and after with labelled links:
  `Existing website (before redesign):` [URL]
  `New Figma redesign concepts:` [URL]
- Otherwise `Live:`, `Figma:` or `GitHub:` labels.
- No per-case relevance notes ("I'm including this because…").
- Full plain URLs only. No Markdown links.

### 4. Personal line (right after the cases)
- One warm line of confidence tied to their world: "i can definitely help make your
  store feel like walking into your showroom"
- One personal observation about their brief, specs or site that shows you read it and
  what it means to you: "with the detail you've put into the project's specs I can see
  how connected you are with the brand, which for me means an impactful project I'd
  love to commit to!"
- When the post has screening questions, hand off to them: "Here are my replies to
  your screening questions :)"

### 5. Screening questions
Answer the post's questions briefly in the same chat voice, after the cases. Point to a
link already in the letter when that answers it ("For your Figma question, the House
of Edward file above is the one to open first."). If the client asks for numbered
answers, number them.

### 6. Approach, matched to the project type

**Design-led projects.** When creative direction and design quality matter, suggest a
focused initial design sprint. Depending on scope, this may be 2–3 developed visual
concepts for the homepage or other priority pages. Explain that the concepts explore
genuinely different directions through typography, layout, visual rhythm, imagery,
hierarchy and brand expression. The purpose is to give the client meaningful options,
explore their preferences together and consolidate the strongest elements into one
distinctive visual language before the remaining pages.
Example: "I'd suggest starting with a focused design sprint exploring the homepage and
product page where I'll create 2–3 full-fledged concepts that differ in style and
rhythm to let you explore the options and consolidate everything in one distinctive
visual language."
Do not reuse this exact approach for every design project. Adjust the number of
concepts and deliverables to the actual scope and budget.

**Development-led projects.** Suggest a fitting technical starting point: reviewing the
existing infrastructure, evaluating integrations, validating a technical specification
or building a proof of concept. Where relevant, describe the technical decisions that
affect cost, reliability and long-term maintenance.

**Redesign and improvement projects.** Start with understanding what already works,
what needs improvement and what should be preserved. Where it fits, propose a focused
audit or an exploration of alternative solutions before the full redesign.

**Migration projects.** Explain the initial assessment, the staging environment, how
you preserve data and URLs and how you validate before switching to production. Focus
on reducing operational risk and a predictable migration process.

### 7. Prove the approach with previous work
Whenever possible, back the proposed process with specific examples from past projects.
These may differ from the main portfolio cases.
- For design projects, prioritize Figma links showing alternative concepts, design
  explorations, wireframes or other evidence of the collaborative process. Don't just
  link another finished website. Show what the proposed process actually looks like.
- For technical projects, use relevant GitHub repositories, implementation examples or
  case studies that show a similar process.
- Only include evidence that genuinely demonstrates the approach.
- If no relevant process example exists, take the closest case and describe how it
  could demonstrate the approach. Flag it as INVENTED in the notes for Denis to confirm.

Phrase it like: "To show you how it looks in practice you can check Whiskey Library and
House of Edward projects where I started off the same way with the clients:" followed
by labelled links on their own lines.

Process proof library:
- Whiskey Library, alternative homepage concepts (premium e-commerce):
  https://www.figma.com/design/D0evPXk6hygKzwvRYJqLnk/Whiskey-Library?node-id=2025-302&t=QJvA3l2T01wwybUF-1
- House of Edward, visual direction exploration (premium home and lifestyle):
  https://www.figma.com/design/hyxV9ygFDhAXlJrdFrUgML/House-of-Edward?node-id=767-2135&t=RtaJsDWkY34e6PNr-1
- Adalysis, 5 homepage concepts on one content spine (SaaS):
  https://www.figma.com/design/VMrnmhXXIELsvUVBN16TSW/Adalysis---Home-page-concepts?node-id=1-4&t=auQE1GKyBCFUUaRd-1
- Ana San Sebastián, three homepage directions before the approved one (real estate):
  https://www.figma.com/design/EEhT6TjtQzk4hYodEqwGiG/ANA-SAN-SEBASTI%C3%81N-Website?node-id=1-2

### 8. Pricing (highest priority)
Never treat the price as an isolated number at the end of the letter.
- When the client asks for pricing, give a preliminary estimate or fixed-price range
  unless Denis already gave the exact amount. Use his number when he does.
- Connect the estimate to the proposed approach and name the 2–3 variables that matter
  most for this project. Don't turn the letter into a quotation document unless the
  client asks for one.
- Pick variables that change how much work the project really takes. Never a count of
  pages, photos, products or gallery items.
- Design and development variables: readiness of branding assets, photography and
  content; building on an existing template versus a custom theme; the number of unique
  page templates; the complexity of custom functionality and integrations; how much
  design exploration the client wants.
- Technical variables: existing infrastructure and code quality; data volume and
  complexity; third-party API requirements; migration and testing requirements;
  integration complexity.
- Put the price on its own line with 💰: "💰 My preliminary fixed-price estimate is
  ~$1,400–2,000 depending on things like branding assets readiness and whether we build
  off of a Shopify template or develop a custom theme."
- Follow it with an invitation to discuss which approach makes the most sense.
- When the client asks for a timeline, give a realistic preliminary one and name
  material dependencies where needed.
- When you propose the range yourself, flag it in the notes for Denis to check.

### 9. Discovery call
Connect the invite to the proposed approach. The call is for exploring the options
together, picking the best approach and agreeing a realistic scope and investment. Keep
it short, friendly and specific.
- Design and general: "I'm happy to discuss what the better approach for your case
  would be on a short introductory call!"
- Complex technical: "I'd love to start the discovery process with a short call where
  we can go through your existing setup and discuss which implementation approach makes
  the most sense."

### 10. Close
"Thanks for reading and hope to talk more soon!
[Name]"

### 11. Questions for the client (separate block)
Keep our questions to the client out of the letter. Write them in their own block after
the letter, headed "Questions for the client", so Denis can send them as a follow-up
message or bring them to the call.
- 2 or 3 questions, numbered.
- Each one moves the project forward: the business goal behind the project, who the
  customers are, what works or fails today, a decision that changes the scope or price.
- Tie each question to something specific in the post or on their site.
- Never ask what the post already answers. No logistics questions (budget, timeline,
  availability) unless the post leaves out something the estimate depends on.
- Same chat voice as the letter, one sentence each.

## Length

- Most letters: 250–350 words.
- Many mandatory screening questions: up to 450 words.
- A short casual post: opener, two cases, personal line, approach with one proof link, price if asked,
  call invite.

## Voice

- A warm, confident freelancer writing to a person, not a company.
- Enthusiasm is welcome: exclamation marks, a ":)", "definitely", "I'd love to".
- First-person opinions and "we" for the shared work ahead.
- Give reasons with "because".
- No passive voice and no inanimate subject doing the action. Write "I keep payments
  in test mode", not "Payments stay in test mode".
- **Never put a comma before "and" or "or"**, including in lists.
- Short paragraphs of one to three lines.
- 1–3 light typos in casual narrative only (a lowercase "i", a letter swap). Never in
  names, links, project names, technical terms or the signature.

## Personal line test (run before sending)

- **Swap test:** would the personal line still make sense in another client's letter?
  Rewrite it around something specific from their post.
- **No verdicts:** never grade the project, the brief or their direction.
- **Call test:** would you say it out loud on a video call?

## Banned

- Em dashes. Colons used as structure inside sentences.
- A comma before "and" or "or".
- "rather than…", "not just X, but Y", contrast tails like ", not a copy of production".
- AI-sounding openers: "is exactly the right direction for…", "my part is turning…",
  "is exactly the kind of build…", "I reviewed… and the gap is clear",
  "I read through the full brief and this is a clean, well-scoped project…".
- Generic expertise observations ("the tricky part is usually…"). Tie it to a real
  project or cut it.
- Restating the job requirements back to the client.
- Formal intros, "I have X years of experience", "I'm confident my skills…",
  "Furthermore/Moreover/Additionally", "I look forward to hearing from you".
- **The "before anything…" family, always.** "before anything gets drawn", "before
  anything starts", "before anything gets done", "before anything else happens",
  "before a single pixel moves". Every one of them announces that a machine wrote the
  sentence. Say the thing itself instead: "I work out who the page is for, then I
  design it".
- Any question to the client inside the letter. They go in the separate block (section 11).
- Bold headers inside the letter.
- Volunteering experience gaps.
- Imaginary portfolio cases without asking first (process examples follow the INVENTED
  rule in section 7).

# Portfolio matching

Read past work from the files bundled with this skill:
- `references/portfolio.md`: all projects, one section each (same data as `references/portfolio.json`).
- `references/case-studies.md`: longer overviews for the projects that have a case study.

Both are a snapshot of the Notion Portfolio and Case studies databases taken on 24 Nov 2026.
If a project is mentioned that isn't in the files, ask for its links and a line about it.

Filter on Engagement, Redesign, Deliverables, Pages designed, Stack, Features,
Industry, Proof level, Story and Case study. Use Story as the starting point for the case
text, then the Bid line, the Design and Dev notes and the case study overview. If a
project has no Story, write one from what's there and say so in the notes.

## Selection pass (silent)

1. From the post, identify functionality, industry, aesthetic, stack, conversion goal
   and client type.
2. Shortlist at least 6 candidates.
3. Pick 2–4 by this priority: same functionality, exact niche, aesthetic fit for design
   jobs, stack for development jobs, shipped work over concepts, familiar examples only
   if they still win.
4. Test each pick: "Why would this client feel this project is about them?" Drop weak ones.
5. When Denis names the projects, use those and still check them against the post's
   hard requirements.
6. Flag staging links (wp4u.link) and client work still in progress in the notes.

## When nothing fits

Stop and ask Denis whether to draft an imaginary case. If he says yes, adapt the
closest real cases, show it headed **IMAGINARY CASE: review before sending** with a note
on what it was adapted from, and use no made-up links, repos or metrics.