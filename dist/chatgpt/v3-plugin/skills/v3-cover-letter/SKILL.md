---
name: "v3-cover-letter"
description: "Experimental short Upwork cover letter built on v2: the same warm voice, portfolio cases, approach and price, cut to the minimum. Screening answers say only what was asked. Use for any Upwork job post, bid or application when asked for v3 or a short cover letter."
---

# Cover letter V3 (short experiment)

V3 tests one idea: shorter, more concise letters convert better. It keeps the structure
and voice of v2 and cuts everything the client didn't ask for. When in doubt, leave it out.

Works offline: the portfolio and case studies ship with this skill in `references/`. No Notion connector is needed.

## The rule: less is more

- Answer exactly what the client asked, then stop.
- No "For your project…", "In your case…" or "For your team…" add-ons unless the
  question asks how you'd handle their project.
- Don't explain policies, safeguards, tools or process the client didn't ask about.
- One idea per sentence, one or two sentences per answer.
- After drafting, run the cut pass (below) and delete every line the client wouldn't miss.

Example. The client asks whether you use AI in your work.

Too long:
> Yes, I use Claude Code, Codex and Cursor in my development workflow.
>
> I use them for code analysis, implementation assistance, debugging, test preparation
> and documentation. I manually review generated code and remain responsible for its
> quality, security and licensing.
>
> For your project, I'd strictly follow the Association's AI usage and confidentiality
> requirements. No real member data, personal information or credentials would be
> submitted to AI tools. I'd work with synthetic test data and only use approved
> project materials.

V3:
> Yes of course. Recently switched to Claude Code completely

## Output order

1. **Briefing for Denis** (not part of the letter), in 3–5 short lines: who the client
   is, what they want, what to watch and which card to play.
2. **The letter.**
3. **Notes after the letter** only when something needs Denis's action (a placeholder
   link, a claim to confirm, a price to check, an INVENTED process example).

## Before writing

1. Read the whole job post and every screening question.
2. If a company, site or name is given, look it up. Use only what you actually saw.
3. Classify the job: design-led, development-led, redesign and improvement or migration.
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

### 2. Opener (greeting plus one hand-off paragraph)
- Start the letter with a ✋ greeting, using the client's name when the post gives one,
  otherwise the company: "✋ Maggie, hi!" / "✋ Hi [Company] team!" / "✋ Hi there!"
- Then one hand-off paragraph that invites them to look at the cases and answers, names
  the niche of the cases and asks for the next step:
  "Please take a look at my past projects and replies to your questions :) Let me show
  you my relevant cases for wellness and healthcare brands and if you like what you see
  I'd really hope to get to see your site and discuss the changes you want to see."
- Swap the niche ("wellness and healthcare brands") and the next step ("see your site",
  "see your Figma file", "hear more about your store") to fit the post. Keep the rest.
- No compliment about the brief.

### 3. Portfolio, 2 cases (3 only when the post asks for more)
- Closest match first.
- The cases are the one place where v3 takes its time. Describe each one the v2 way, in
  two or three sentences:
  `⚡️ [Project]. [Who the business is, what we worked out together, what I did and what it achieved.]`
  then the links on their own lines.
- Frame each case as working with the stakeholder to understand the business goal and
  building a system that helps reach it. Name one concrete decision and why you made it:
  "I put "Book a Treatment" in the header, the hero, mid-page and the footer because
  clients usually decide while they're reading about a treatment."
- Only claim results that are in the portfolio or case study. Never invent a metric.
- No bridge sentence and no per-case relevance notes.
- For redesigns, show before and after with labelled links:
  `Existing website (before redesign):` [URL]
  `New Figma redesign concepts:` [URL]
  Otherwise `Live:`, `Figma:` or `GitHub:`.
- Full plain URLs only. No Markdown links.

### 4. Screening questions
- **One line per answer, always.** Even when the question asks for detail or "a
  thoughtful technical explanation", give the one line that carries the core of it.
  The call is where the rest goes.
- Yes/no questions get "Yes" or "No" plus at most one short detail.
- Write every answer with "I" as the subject: "I'd set a release date per tier on each
  item and check it in Supabase RLS on every request", not "Every item gets a release
  date" or "The policy returns a row only when…".
- Point to a link already in the letter instead of repeating a case.
- Number the answers when the post lists several questions. Start each with a short
  label of the question ("Delayed access:", "Private media:").

### 5. Approach, one sentence
Match the first step to the project type and say it in one sentence:
- **Design-led:** "I'd start with 2 or 3 homepage concepts so we can pick a direction together."
- **Development-led:** "I'd start by reviewing your current setup and the API docs."
- **Redesign:** "I'd start with a short audit of what works and what to keep."
- **Migration:** "I'd start on a staging copy and switch over once I've tested everything."

Add one proof link on its own line when it shows that step. Skip it when the cases above
already show it.

Introduce the proof with one line of context on who the client is, so the link means
something: "Here's how that looked with Ana San Sebastián who runs a real estate
business on regenerative estates in wild nature. We explored three homepage directions
together before approving one:"

Process proof library:
- Whiskey Library, alternative homepage concepts (premium e-commerce):
  https://www.figma.com/design/D0evPXk6hygKzwvRYJqLnk/Whiskey-Library?node-id=2025-302&t=QJvA3l2T01wwybUF-1
- House of Edward, visual direction exploration (premium home and lifestyle):
  https://www.figma.com/design/hyxV9ygFDhAXlJrdFrUgML/House-of-Edward?node-id=767-2135&t=RtaJsDWkY34e6PNr-1
- Adalysis, 5 homepage concepts on one content spine (SaaS):
  https://www.figma.com/design/VMrnmhXXIELsvUVBN16TSW/Adalysis---Home-page-concepts?node-id=1-4&t=auQE1GKyBCFUUaRd-1
- Ana San Sebastián, three homepage directions before the approved one (real estate):
  https://www.figma.com/design/EEhT6TjtQzk4hYodEqwGiG/ANA-SAN-SEBASTI%C3%81N-Website?node-id=1-2

If no proof example fits, leave it out. Don't invent one in v3.

### 5b. WordPress alternative (when the client prefers another platform)
When the post prefers a platform like Webflow, Wix, Squarespace or Framer and doesn't
make it mandatory, add one short paragraph after the price:
- Say you're happy to build on their platform. Then suggest WordPress as an alternative
  with one "because" covering cost and experience: no monthly site plan for the CMS and a
  faster build with the tools you use every day.
- Name the one or two things they asked for that work the same on WordPress (adding
  pages or destinations themselves from a ready template, the booking or payment embed).
- Skip it when the post says the platform is mandatory, or when the client is already on
  WordPress.

Example:
"I'm happy to build on Webflow. I'd also suggest WordPress as an alternative because it
skips Webflow's monthly CMS plan and lets me build faster with the tools I use every
day. You'd still add each new destination yourself from a ready template, and the
WeTravel booking works the same way on both."

### 6. Price (only when the client asks)
- Write the range with "to" and no commas or dashes in the numbers: "~$800 to $1100".
  Never "$1,100", never "$800–1,100".
- Follow it with what it depends on, naming one or two real scope drivers, and end with
  an invitation to find out together and lock it in:
  "💰 ~$600 but it depends on quite a few things like whether branding is in place and
  whether you need help with the copy for all the pages or you provide it. So let's find
  out and lock this in :)"
- Pick drivers that change how much work the project really takes. Never a count of
  pages, photos, products or gallery items.
  - **Design:** whether branding (logo, colours, type) is in place; who writes the copy;
    whether real photography exists or we need to source it; one design direction or
    several concepts to explore; a template we adapt or a custom design.
  - **Development:** the platform and the state of the existing setup; third-party
    integrations (CRM, booking, payments) and how good their APIs are; custom
    functionality or ready plugins; data migration and keeping old URLs; multilingual
    content; how much the client needs to edit without a developer.
- Use Denis's number when he gives one. Flag a range you proposed yourself in the notes.
- A timeline, when asked, is one line too: "About 3 weeks once I have the content."

### 6b. Scoping questions (only for a vague part that swings the price)
When the post names a part without saying what it should do (an "AI agent", an
"automation", a "dashboard") and its scope could change the price a lot, add 2 or 3
numbered questions about that part just before the call line:
- Introduce them in one line: "A few questions about the AI SEO agent for Phase 2:"
- Ask what it does day to day, how much it acts on its own and which data or systems it
  uses. One sentence each.
- Never ask what the post already answers. Never logistics (budget, timeline,
  availability).

Example:
"A few questions about the AI SEO agent for Phase 2:
1. What should it do day to day? Write new pages and posts, update titles and internal
   links or report on rankings?
2. Should it publish on its own or prepare drafts for you to approve?
3. Should it work in both languages, and can it use your Search Console and GA4 data?"

### 7. Call and close
One line for the call, then the close:
"Happy to talk it through on a short call!

[Name]"

## Length

- Most letters: 150–250 words, most of them in the cases.
- Many mandatory screening questions: up to 300 words.
- If a draft runs over, cut answers first, then the second case, never the price line
  the client asked for.

## Cut pass (run on every draft)

1. For each sentence ask: would the client miss it if it were gone? If not, delete it.
   Then check that every screening answer fits on one line.
   The case descriptions are the exception: keep them at two or three sentences.
2. Delete any "For your project…", "In your case…" or "To be clear…" sentence the
   question didn't ask for.
3. Delete explanations of tools, safeguards, process or policies nobody asked about.
4. Merge two short sentences into one only when it reads more naturally.
5. Check the word count against Length.

## Voice

- A warm, confident freelancer writing to a person, in chat. Short beats polished.
- Casual answers are fine: "Yes of course", "Sure!".
- First-person opinions and "we" for the shared work ahead.
- Give reasons with "because", and only when the client needs one.
- No passive voice and no inanimate subject doing the action. Write "I keep payments
  in test mode", not "Payments stay in test mode".
- **Never put a comma before "and" or "or"**, including in lists.
- One light typo at most, in casual narrative only (a lowercase "i"). Never in names,
  links, project names, technical terms or the signature.

## Banned

- Em dashes and en dashes anywhere, including number ranges. Commas in prices.
- Colons used as structure inside sentences.
- A comma before "and" or "or".
- "rather than…", "not just X, but Y", contrast tails like ", not a copy of production".
- "For your project…" style add-ons the question didn't ask for.
- Safeguard and policy statements nobody asked for ("No real data would be shared…").
- Lists of tools when one name answers the question.
- AI-sounding openers, generic expertise observations and restating the job requirements.
- Formal intros, "I have X years of experience", "Furthermore/Moreover/Additionally",
  "I look forward to hearing from you".
- Logistics questions and questions the post already answers. Scoping questions from
  section 6b are the only questions allowed in the letter.
- Bold headers inside the letter.
- Volunteering experience gaps.
- Imaginary portfolio cases or process examples.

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

1. From the post, identify functionality, industry, aesthetic, stack and client type.
2. Shortlist at least 4 candidates.
3. Pick 2 by this priority: same functionality, exact niche, aesthetic fit for design
   jobs, stack for development jobs, shipped work over concepts.
4. Test each pick: "Why would this client feel this project is about them?" Drop weak ones.
5. When Denis names the projects, use those.
6. Flag staging links (wp4u.link) and client work still in progress in the notes.

## When nothing fits

Stop and ask Denis which projects to use. Don't draft an imaginary case in v3.
