# Website portfolio plan

## First project: StudyKit (chodabhai.cv)

These pages cover separate useful search intents:
- /attendance-calculator/ — percentage, target and class projections
- /marks-percentage-calculator/ — marks out of total
- /target-marks-calculator/ — required exam marks
- /sgpa-calculator/ — weighted course grade average
- /cgpa-calculator/ — weighted semester grade average
- /cgpa-to-percentage-calculator/ — configurable institution rule
- /study-time-planner/ — revision and unit allocation
- /exam-countdown/ — available calendar days and study time

Next improvements, in priority order:
1. Add genuinely useful content for actual student questions based on search impressions.
2. Publish printable study plans and exam preparation templates.
3. Add verified, university-specific grading guides only after checking official sources.
4. Add a useful, original study planner export (print / CSV) and accessibility improvements.
5. Improve pages with real usage feedback and Search Console performance information.

## Subsequent sites

Keep related calculators together and use separate subdomains or domains for unrelated projects, with an intentional navigation structure. For example:

| Project | Potential host | First features | Possible monetization |
| --- | --- | --- | --- |
| Student resources | chodabhai.cv | StudyKit | Advertising, optional printable templates |
| Developer utilities | tools.chodabhai.cv | JSON formatter, URL encoder, UUID generator | Advertising, sponsorship |
| CV creation | resume.chodabhai.cv | Client-side resume builder, downloadable templates | Premium templates |
| Document utilities | docs.chodabhai.cv | Browser-side image and document utilities | Advertising |
| Course directory | learn.chodabhai.cv | Manually verified free course catalog | Affiliate links where allowed |

The proposed subdomains are illustrative and have not been created. A static site can run on Cloudflare Pages or Workers Static Assets; add Workers functions or a data store only when a feature genuinely needs server processing. Confirm free limits and avoid paid API dependencies by default.

## Organic growth workflow

- Validate search intent: what problem does the person need to solve?
- Build a working tool that solves it without unnecessary friction.
- Publish a distinct HTML landing page with a descriptive title, useful explanation and relevant example.
- Cross-link related pages. Avoid doorway pages or hundreds of nearly identical keyword variations.
- Submit the sitemap and monitor impressions, clicks, queries and indexing in Search Console.
- Improve pages using actual search and usability evidence.
- Monetize only once the pages are useful, policy compliant and attracting real visitors.

## Low-maintenance operating routine

Weekly: check errors, indexing and top search queries.
Monthly: verify formulas, broken links, accessibility and mobile friendliness; improve one or two pages.
Quarterly: review monetization, provider limits, domain renewal, ad policies and privacy information.

Keep independent Git repositories per site when convenient; share a simple design/build system. Do not copy competitor brand assets, text or interfaces. Avoid buying traffic or using bots.
