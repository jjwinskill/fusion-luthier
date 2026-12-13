# Sourcing sites: where to check stock, and how to read them

P35 step 4 uses this catalogue. Update a row whenever a check teaches something new: a site that started blocking, or a better stock signal. Date every change.

## How to reach a site

Use the first method that works, and record it in the table:

1. **Automated read** (WebFetch, or the server's own API).
2. **The built-in browser pane,** for sites that refuse automated reads. Read the page as text, not screenshots.
3. **The owner clears a human check.** If a "verify you're human" page appears, ask the owner to clear it in the browser pane, then continue reading. Claude never solves CAPTCHAs or other bot checks itself.
4. **The owner reads it.** If the site still can't be reached, ask the owner to check and paste the stock and price, and record them as "owner-reported" with the date.

Respect a site's terms: read pages as a shopper would. Don't scrape catalogues in bulk, and don't hammer a site with repeated requests.

## United States

**Major sellers** count as "major" for Tier 1 [D-082]. Access is as observed during our research in December 2026.

| Seller | Kind | Access | Stock signals | Notes |
|---|---|---|---|---|
| StewMac (stewmac.com) | Luthier supplier, major | Automated read works | "In stock", "Backordered", "ships in N days" | Also publishes routing templates and drawings |
| Sweetwater (sweetwater.com) | Retailer, major | Untested | "In stock", "On order", "Ships …" | Strong on pickups and complete bridges |
| Guitar Center / Musician's Friend | Retailer, major | Untested | "In stock", "Backordered" | Same parent company, so they count as one seller |
| Allparts (allparts.com) | Parts distributor, major | Untested | Per-item stock | Sells many makers' parts under its own SKUs |
| Amazon US | Marketplace | Untested; often blocks automated reads | "In stock", seller name | Counts only when sold by the maker or a reputable dealer |
| Philadelphia Luthier Tool | Luthier supplier | Untested | Per-item stock | |
| Warmoth (warmoth.com) | Parts maker and seller | **Blocks automated reads** (HTTP 403) | | Use the browser pane |
| Fender (fender.com, support.fender.com) | Maker store | **Blocks automated reads** (HTTP 403) | | Genuine Fender parts; use the browser pane |
| Reverb (reverb.com) | Marketplace | Partial (search snippets) | Listing stock | New stock only counts; used is Tier 4 |
| Maker stores (Gotoh, Seymour Duncan, Lollar, Callaham and others) | Maker direct | Varies | Varies | A maker-only store is Tier 2 at best |

## Other countries

Add a section per country as buyers need it, with the same columns. Start from the big domestic music retailers and luthier suppliers, and the makers' regional dealers. Example: Thomann is the major seller across the EU and UK, and ships to many countries.

## Reference sites that block automated reads (not shops)

Autodesk forums and blog, TDPRI, some luthier forums, Modern Machine Shop, and Woodworking Network often refuse automated reads. Use the browser pane for them too.
