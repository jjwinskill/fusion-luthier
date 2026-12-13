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
| StewMac (stewmac.com) | Luthier supplier, major | Automated read (WebFetch) returns the variant stock text on product pages too (13 Dec 2026, 8 pages); it doesn't return review ratings or dates | "In stock, ready to ship!", "Email when available", "unavailable for purchase or backorder" | Also publishes routing templates and drawings |
| Sweetwater (sweetwater.com) | Retailer, major | **Blocked** (403) to automated reads. The browser pane read a product page with no human check on 13 Dec 2026; the "Press & Hold" check may still appear | "In Stock!"; "Backordered - More On The Way!" with "Estimated <date>" (out, dated) | Search snippets aren't evidence [F2-19] |
| Amplified Parts | Parts retailer | **Blocked** (403); the browser works. `/search?keywords=` returns 404: find product URLs with a web search limited to the domain | "In Stock" for the selected variant; "will be placed on backorder" | Didn't list the Switchcraft 151 (13 Dec 2026) |
| Allparts (allparts.com) | Parts distributor, major | Rate-limited (429); the browser works. In the pane, `fetch('/products/<handle>.js')` and `/search/suggest.json` give `available` per variant | Page "In stock" / "Add to cart" | `created_at` shows when the item was listed on this store (many say Jan 2019, the store's migration date): a floor, not the product's age |
| Fender US store (fender.com) | Maker store | 403 to automated reads; the browser works | Shopify: the same `.js` route; `available` may include pre-order | Genuine Fender parts |
| Guitar Center / Musician's Friend | Retailer, major | Automated read works (13 Dec 2026) | The page may show "Add to Cart" with **no** stock text: treat that as unknown | Same parent company, so they count as one seller |
| Amazon US | Marketplace | Untested; often blocks | "In stock", seller name | Counts only when sold by the maker or a reputable dealer |
| Warmoth (warmoth.com) | Parts maker and seller | 403 to automated reads | | Use the browser pane |
| Philadelphia Luthier Tool, American Musical Supply | Suppliers | Untested | | |
| Reverb (reverb.com) | Marketplace | Snippets only | Listing stock | New stock only counts; used is Tier 4 |
| Hipshot, Mastery, Callaham (maker direct) | Maker stores | The browser works | Hipshot is Shopify; Mastery says "In stock*"; Callaham shows no stock signal | A maker-only store is Tier 2 at best |
| WD Music (US Wilkinson and Kluson distributor) | Distributor | **Blocked**, with a Cloudflare human check | | Owner check needed |
| Adorama | Retailer | Blocked (403) | | |
| Mouser (mouser.com) | Electronics distributor | **Blocked:** automated read times out; the browser pane gets 403 | | Owner check needed. Stocks Switchcraft parts |
| Lollar (lollarguitars.com) | Maker store | Automated read works | No stock or lead-time text; "Add to Cart" only | Lead time unknown: ask Lollar. Maker-only, so Tier 2 at best |
| Fralin (fralinpickups.com) | Maker store | 403 to automated reads; the browser works | "Estimated Lead Time: N Weeks" (made to order) | `/product/p-90/` redirects to the humbucker-cover model; the soapbar is `/product/p90/` |
| Seymour Duncan (seymourduncan.com) | Maker site | Automated read works on `/pickup/<model>`; `/single-product/<name>` can land on the home page | No stock signal | Gives specs; buy at dealers |
| Switchcraft (switchcraft.com) | Maker site | Automated read returns an empty page (13 Dec 2026); untested in the browser pane | No stock signal | Drawings for the toggles and jacks; StewMac and Allparts pages give the key toggle dimensions. Mouser stocks Switchcraft but is blocked |
| Exotic Wood Zone (exoticwoodzone.com) | Wood dealer | Untested | "In stock - N items available" (snippet) | Quartersawn hard maple neck blanks; no roasted ones seen |

### Reading US stock signals (F2, Dec 2026)

Acronyms in this section: JSON (JavaScript Object Notation); SKU (stock-keeping unit); US (United States).

**Count sellers correctly.**
- Guitar Center, Musician's Friend and Music & Arts are one company: count them as one seller.
- A maker's own store is one seller; with nobody else, the part is Tier 2 at best.
- A distributor (Allparts, WD Music) and the retailers it supplies count as separate sellers.
- Amazon counts only when "Ships from / Sold by" names Amazon, the maker or an authorised dealer. An overseas marketplace seller doesn't count.
- Reverb counts only for new stock from a shop marked as an authorised dealer.
- Thomann's US site ships from Germany, so it isn't a US seller.

**Read the signal, not the button** [F2-19].

| Signal | Meaning |
|---|---|
| "In stock, ready to ship!" (StewMac), "In Stock!" (Sweetwater), "In Stock" (Amplified Parts), `available: true` (Shopify JSON) | In stock today. Check the variant (finish, block size) you need: pages often show only the selected one |
| "Only N left" | In stock, fragile: buy now or plan for a gap |
| "Backorder" with a date | Out, with an expected date; it can slip. Over about 4 weeks means Tier 3 |
| "Email when available", "Notify Me", "unavailable for purchase or backorder", schema.org `PreOrder` | Out, with no date |
| "Made to order", "special order", "may take several months" | A lead time, not stock |
| A search snippet saying "In Stock" | Unknown. Note the page's index age; confirm on the page or ask the owner |
| A bot check or a 403 page | Unknown. P35's access order: browser pane, then the owner |
| "Backordered - More On The Way! … Estimated <date>" (Sweetwater) | Out, with a date. Within about 2 weeks it can still meet Tier 1's shipping test; treat repeat backorders as fragile |
| "Estimated Lead Time: N Weeks" (maker stores such as Fralin) | Made to order: a lead time, not stock |
| "Add to Cart" with no stock text (Guitar Center, Lollar) | Unknown. The button isn't a stock signal |

**Shopify stores** (Allparts, Fender, Hipshot and others, Dec 2026):
- `/products/<handle>.js` returns every variant with its SKU, price and `available` flag.
- `/search/suggest.json?q=<words>&resources[type]=product` lists matching products with `available`.
- Read these as a shopper would, one product or search at a time, in the browser pane when automated reads are refused.
- `available: true` can include "continue selling when out of stock". Confirm "Add to cart" against "Notify me" on the page.

**History in one pass.**
- Review dates on the product page (StewMac's HTML carries them) show the years on sale.
- Thomann's "available since" dates help too, even for a US buyer.
- Search snippets that say "back in stock" or "backorder" date past gaps.
- So does a maker's "made to order" note.
- Record what you found, with dates, in the parts list.

**Drawings.**
- Note whether the maker publishes a dimension drawing.
- Some sellers host the maker's drawing as a "Dimensions" file (Amplified Parts).
- StewMac's routing templates name the parts they fit.
- A part with no drawing must be bought and measured before the cut files go out (D-022).

## Other countries

Add a section per country as buyers need it, with the same columns. Start from the big domestic music retailers and luthier suppliers, and the makers' regional dealers. Example: Thomann is the major seller across the EU and UK, and ships to many countries.

## Reference sites that block automated reads (not shops)

Autodesk forums and blog, TDPRI, some luthier forums, Modern Machine Shop, and Woodworking Network often refuse automated reads. Use the browser pane for them too.
