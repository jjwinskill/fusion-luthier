# C0: Jeff Strater's Fusion file, read directly (lead, 13 Dec)

Josh OK'd downloads on 13 Dec. Two files from Thingiverse thing:1465741 ("Parametric Electric Guitar (Customize & Make your own!)", CNCRouterParts, 6 Apr 2016, CC BY-SA) were saved through the browser:
- `downloads/lead/strater-thing-1465741/3D_Sculpted_Guitar_Solid_Body_v2.f3d` (3,846,352 bytes);
- `downloads/lead/strater-iges/3D_Sculpted_Guitar_Solid_Body_v2.iges` (434,727 bytes).

The page lists a third file, an .stl (567.1 KB), which wasn't downloaded. A direct `curl` of the zip got Thingiverse's bot check (HTTP 403), so the files came through the browser pane instead.

An .f3d is a zip archive. It was unpacked into the scratchpad and read with text tools and `python3 -I` (nothing in it was run). It wasn't opened in Fusion, and Josh's Fusion wasn't touched.

## What the file shows

### The dome's T-spline cage: 8 × 8 faces, 81 control points

`FusionAssetName[Active]/TSplines.BlobParts/*.tsm` is plain text: T-spline format `#TS0200`, degree 3, units metres.
- It holds 81 vertices, 64 faces and 144 edges. That is exactly a 9 × 9 grid of points (8 × 8 faces; 2 × 9 × 8 = 144 edges).
- It's a single regular grid, so it's all quads.

This is the first real number for cage size. Round one's "6 × 8 faces, 63 vertices" (B1) was its own judgement, marked UNVERIFIED, and the playbook (1.5) carried it forward. Strater's proven body used 8 × 8, still coarse next to the 352-point fit that failed in our draft. **Playbook change:** start at 6 × 8 or 8 × 8, and cite Strater's 8 × 8 (81 points) as the known-good size. Keep the cap at about 8 × 10.

### His CAM settings

CAM means computer-aided manufacturing. `Toolpath/Iron.Document/theIronDoc.irondoc` is plain XML, written by Fusion 360 CAM 2.0.1957 in April 2016. There are 18 operations. The library has 14 tools, ball noses included, but **every operation uses a flat end mill**. B1 already said he used one 1/4" flat end mill for almost everything, to avoid tool changes; the file confirms it.

| Operation | Strategy | Tool | Key settings |
|---|---|---|---|
| Rough the carve | Adaptive clearing | 6.35 mm (1/4") flat | 3.8 mm (0.15") maximum stepdown; optimal load 40% of the diameter (2.5 mm); 0.5 mm stock left; 22,000 rpm; 3,048 mm/min (120 in/min) |
| Flat areas | Horizontal | 1/4" flat | 24,000 rpm, 2,540 mm/min (100 in/min) |
| Finish the top | Parallel | 1/4" flat | **1.27 mm (0.05") stepover; only slopes 0–25°**; contact-only; tolerance 0.01 mm (0.0004"); 24,000 rpm; 5,080 mm/min (200 in/min) |
| Cavity and pocket floors | Morphed spiral, 2D pocket | 1/4" flat | spiral at a 50% stepover; 2D pockets leave 0.5 mm (0.02") stock |
| Small features | 2D contour, pocket, drill | 3.175 mm (1/8") and 1.59 mm (1/16") flats | 1.5 mm stepdowns on the 1/16" |
| Outline | 2D contour with tabs | 12.7 mm (1/2") flat | 2.54 mm (0.1") stepdowns; **tabs 10 mm (0.4") wide × 6.35 mm (0.25") high, every 127 mm (5")** |
| Face the blank | Face | 1/4" flat | 5.1 mm (0.2") stepover |
| Holes | Drill cycle with end mills | 1/4", 1/8", 1/16" | plunge drilling with the mill |

**Two of these matter for us:**
1. **His finishing pass covered only slopes up to 25°, with a flat end mill.** Steeper areas kept only the adaptive roughing: 0.5 mm of stock in 3.8 mm steps, sanded by hand. His top is gentle. Ours is steeper at the edge roll and the bass crease, so a flat end mill would leave terraces there.
   - Ask the shop: will they finish the steep areas with a ball nose, using a steep-and-shallow strategy or a second finishing pass?
   - Or do we accept sanding there?
   - Run Fusion's slope analysis on our carve to show how much of the surface is steeper than 25°.
2. **Tabs on the outline cut:** 10 × 6.35 mm, every 127 mm, with a 1/2" bit. That's a reference size to give the shop. Tab size is their call (playbook 1.12).

### IGES (initial graphics exchange specification)

The IGES file is in inches. It has 61 trimmed B-spline surfaces and 161 B-spline curves. The body is about 283 × 402 mm (11.15" × 15.83") in plan.
- Flat levels on the curves sit at 0, 3.2 mm (0.127", which looks like the 1/8" cover shelf), 9.5 mm (0.375") and 25.4 mm (1.000").
- The highest curve point is 41.2 mm (1.623").

These levels haven't been matched to features, and the surfaces' control points run past their trims, so don't read thickness or depths from this without opening the model in Fusion. Low value. Kept for completeness.

### Not found

User parameter names aren't readable in the design streams (`BulkStream.dat` and `MetaStream.dat` are binary). Reading his parameter table means opening the .f3d in Fusion. That opens a new document and uploads it to Josh's Fusion project, so it needs Josh's say-so and a moment when his own design is saved.
