# Channel rules

## Upwork portfolio item (published through the Upwork connector)

| Field | Limit | Rule |
|---|---|---|
| title | 70 chars | Outcome and project type. Client name only if approved. |
| role | 100 chars | "Web Designer & WooCommerce Developer" style, matching what I did. |
| project_goal | ~1 sentence | The client's goal in plain words. |
| description | 600 chars (house limit) | Problem → what I built (3–5 concrete features) → result with a number. First person. |
| skills | 1–5 | Real Upwork skill names: WordPress, WooCommerce, Web Design, Figma, Payment Gateway Integration, etc. |
| attachments | 1–25 images, ≤4000 px, ≤10 MB | Homepage first (it becomes the cover), then key screens. Export at `maxDimension` 4000; tall pages are clamped to 4000 px on the long edge. |
| project_url | | Live site, if approved. |

**Text slides (always).** The API takes only images and PDFs, so Upwork's own text blocks
are out of reach. Make four text slides from the master case and alternate them with the
screenshots: cover screenshot → Challenge → screenshot → What I built → screenshot →
Compliance or the key integrations → screenshot → Results.

- Copy `assets/upwork-slides.html`, replace the copy and restyle the gradient and accent
  colour to the client's brand. Keep each slide to a heading plus 3 bullets or 4 cards.
- Render with `node scripts/render_slides.js <folder>` (1600×1000 at 1.5x) and convert to
  JPG. Look at every slide for wrapping or overlap before you send it.
- Slide copy follows the same CLAUDE.md rules as everything else.
- `update` with `add_attachment_file_uids` only appends. To interleave the slides with
  images already on Upwork, re-upload everything in order and remove the old
  attachment ids in the same update (with the user's yes).

**Account.** `list_accounts` can return a freelancer profile and an agency. Ask which one
the case goes on. `manage_portfolio` covers the freelancer profile. Agency portfolio
projects go through `update_agency`.

**Images.** The connector cannot take files from me. `start_attachment_upload`
(context `portfolio`) returns a short-lived upload page. Save the JPGs where the user
can open them, give them the link right away (it expires in minutes) and poll
`get_upload_status` for the `file_uid`s. Calling `start_attachment_upload` itself needs
the user's yes.

Every `create`, `update` and `publish` call returns a preview. Show it and wait for an
explicit yes before `confirm_preview`. Never publish on the strength of the original
request alone.

## Website (WordPress)

Lives as Part 3 of the Notion page. The user pastes it into WordPress. Keep paragraphs
to one or two lines. Headings match the master case so the two stay in sync.

## Figma case layout (only when asked)

- Load `figma:figma-use` before any `use_figma` call.
- Ask: page "Case study" in the project file, or a new file.
- 1440 px wide frames, one per master case section, stacked vertically with 0 gap.
- Reuse the project's own type styles and colours (read them with `get_variable_defs`
  or from the homepage). Don't invent a new look.
- Text comes from Part 2 of the Notion page, unchanged.
- Images are the same frames used in the gallery (instances or duplicated frames,
  scaled to fit). Never redraw a screen.
- Finish with a screenshot of the full layout and share it with the user.
