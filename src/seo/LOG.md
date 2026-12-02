# SEO log

- 2026-12-02: Guides system added (hidden from header). First guide published: amazon-account-suspended-what-to-do. Google Search Console verified (HTML file, account amzscript@gmail.com) and sitemap submitted. seo_check.py added; fixed broken Privacy link on subpages; shortened long titles/descriptions.
- 2026-12-02: Guide 2 published: us-llc-for-non-residents (test of the full pipeline before the daily task starts).
- 2026-12-02: First full audit (claude-seo page checks on all 48 pages + GEO). Fixed: llms.txt added, WebSite + BreadcrumbList schema, longer About/Services/Privacy/Guides titles, logo image dimensions (CLS), guides hub intro text.
- 2026-12-02: Lighthouse (Chrome DevTools MCP): Accessibility 94->100 (contrast, footer heading order), SEO 100, Best Practices 100, Agentic 100. Mobile LCP on Slow 4G + 4x CPU: 2.74s -> 2.48s (non-blocking fonts, hero text no fade). Desktop LCP 0.68s, CLS 0.
- 2026-12-03 (Thu, health): build + seo_check 0 errors; fixed the only warning (404 description too short). Service page rotation starts at amazon-private-label (next: amazon-wholesale): intro now uses "Amazon private label" naturally, added 3 FAQs (trademark/Brand Registry, permanently affixed brand name, Private Label vs Wholesale) checked against sell.amazon.com Brand Registry requirements.
