# Fusion MCP server: tool list as served (12 Dec 2026)

Captured read-only with an MCP `tools/list` call to http://127.0.0.1:27182/mcp on Josh's Mac (Fusion Personal licence), via `runs/2026-10-25-offset-fly/drawings/fusion/fusion_mcp.py`. This is the server's own description of its tools, verbatim.

## fusion_mcp_electronics_read

```text
Read Fusion Electronics design data (schematic, board, library). Requires an active Electronics document.

=== ENTITY TYPES ===
Pass one of these as "entity_type". Omit "object" for all rows and columns.

  electronics.AirWire - An unrouted connection between two separately connected parts of a signal.
  electronics.Board - The PCB board design for a product.
  electronics.Bus - A multi-bit bus on a schematic sheet.
  electronics.BusDefinition - Logical bus identity shared by bus wires within a schematic or module scope.
  electronics.Circle - A circle on a schematic sheet, board, library symbol, or package.
  electronics.Contact - A pad, pin, or contact point on a package footprint.
  electronics.ContactRef - Links a contact to a board signal in the package editor / connectivity.
  electronics.Device - A device in a library (symbol and package association).
  electronics.DeviceAttribute - An attribute value given for a device, identified by name.
  electronics.DeviceSet - A set of related devices in a library (name, description, and defaults).
  electronics.DeviceSetAttribute - An attribute value given for a device set, identified by name.
  electronics.Dimension - A linear or angular dimension on a board or schematic.
  electronics.DocumentAttribute - A document-wide attribute definition on a board or a schematic, identified by name.
  electronics.Element - A board component element: placement, name, and links to its package and 3D model.
  electronics.Error - A design check (ERC or DRC) error or warning in a board or schematic.
  electronics.Frame - Title block / frame on a sheet or board: grid, border, and bounds.
  electronics.Gate - A logical gate in a device set linking a symbol to the schematic.
  electronics.Grid - The drawing grid: spacing, style, and unit settings.
  electronics.Hole - A non-plated or drilled feature on a board or in a package footprint.
  electronics.Instance - A placed gate of a part on a schematic: position, name, and attributes.
  electronics.InstancePin - A pin of a schematic instance with its position on the sheet, net, pad numbers and no-connect mark. Rows are enumerated per instance; the row id is not an object id.
  electronics.Junction - A wire tee junction in a net segment or sheet context.
  electronics.Label - A net name label on a wire segment in the connectivity.
  electronics.Layer - A drawing, signal, or user layer in a board or schematic.
  electronics.Library - A library of symbols, devices, and footprints used in a design.
  electronics.LibraryAttribute - An attribute value given for a whole library, identified by name.
  electronics.Module - A reusable schematic block (hierarchical module with sheets and ports).
  electronics.ModuleInstance - A placed module instance on a schematic: name, position, and variant.
  electronics.Net - A net on a schematic sheet.
  electronics.NetClass - Design rules for a net class: name, default trace width, and minimum drill.
  electronics.Package - 2D land-pattern (footprint) definition in a device library, including bounds and description.
  electronics.Package3D - 3D package model in a device library, linked to a 2D footprint and described for placement.
  electronics.Pad - A through-hole pad (or long pad) on a board, including drill, shape, and signal.
  electronics.Part - A placed device instance (component) on a schematic.
  electronics.PartAttribute - An attribute definition on a part, identified by name.
  electronics.Pin - A pin on a library symbol, including name, position, and electrical mapping.
  electronics.PinRef - A logical connection from a net segment to an instance pin.
  electronics.PlacedAttribute - A name/value attribute drawn on a board or a schematic sheet, on an element or an instance.
  electronics.PolyCutout - A polygonal cutout region in a board, package, or symbol.
  electronics.PolyPour - A copper or metal pour (filled polygon) with isolation, rank, and hatch options.
  electronics.PolyShape - A polygon outline or fill region in a board, package, or schematic context.
  electronics.Port - A module block interface pin (hierarchical port definition).
  electronics.PortInst - Port instance on a module schematic symbol.
  electronics.PortNetMappingEntry - One entry in a bus port instance net mapping: an internal bus spec paired with its external bus spec.
  electronics.PortRef - Connects a module block port to a net or bus wire segment in the design.
  electronics.Rectangle - A rectangle shape on a schematic sheet, board, library symbol, or package.
  electronics.Schematic - Schematic design content.
  electronics.Segment - A line segment in a net or bus: connects junctions, wires, and ports.
  electronics.Sheet - A single page of schematic circuitry within a design or module.
  electronics.Signal - A copper signal (net) on a board with routing and DRC state.
  electronics.Smd - A surface-mount pad (SMD) on a board or package footprint, with size and mask options.
  electronics.Spline - A smooth curved board trace (spline) on a copper layer.
  electronics.Symbol - Schematic symbol definition in a device library, including pin layout and appearance.
  electronics.Technology - A technology string on a device (BOM/assembly build option).
  electronics.TechnologyAttribute - An attribute definition on a device technology, identified by name.
  electronics.Text - A text or label on a board, symbol, or sheet.
  electronics.UnconnectMark - A no-connect mark placed on an instance pin.
  electronics.Variant - A part build variant: technology, value, and population.
  electronics.VariantDef - Defines a part variant in a design (name and parent design container).
  electronics.Via - A plated through-hole via on a board stack.
  electronics.Wire - A wire segment on a schematic sheet or board signal trace.

=== QUERY SHAPE ===
  { "entity_type": "electronics.<Class>",
    "object": { "fields": [...], "filters": [{"property": "...", "op": "eq", "value": ...}],
                "pagination": { "limit": 100, "offset": 0 } } }

=== EXAMPLES ===
  All wires:
    { "entity_type": "electronics.Wire" }

  Net names only:
    { "entity_type": "electronics.Net", "object": { "fields": ["name"] } }

  Nets named GND:
    { "entity_type": "electronics.Net", "object": { "filters": [{"property": "name", "op": "eq", "value": "GND"}] } }

=== DISCOVERY ===
  resource://mcp.electronics_entity_types       - all types with active-workspace hints
  resource://mcp.electronics_schema_<class>     - properties and filter operators for one type

```

Input schema:

```json
{
 "properties": {
  "entity_type": {
   "description": "One of the listed electronics.<Class> values. Per-class fields and filter operators: resource://mcp.electronics_schema_<class>.",
   "enum": [
    "electronics.PlacedAttribute",
    "electronics.Bus",
    "electronics.BusDefinition",
    "electronics.Circle",
    "electronics.Contact",
    "electronics.Element",
    "electronics.Frame",
    "electronics.Gate",
    "electronics.Hole",
    "electronics.Grid",
    "electronics.Instance",
    "electronics.Junction",
    "electronics.Label",
    "electronics.Layer",
    "electronics.Module",
    "electronics.ModuleInstance",
    "electronics.Net",
    "electronics.Signal",
    "electronics.Pad",
    "electronics.Part",
    "electronics.Pin",
    "electronics.PinRef",
    "electronics.PolyCutout",
    "electronics.Spline",
    "electronics.PolyPour",
    "electronics.PolyShape",
    "electronics.Port",
    "electronics.PortInst",
    "electronics.PortRef",
    "electronics.Rectangle",
    "electronics.Segment",
    "electronics.Sheet",
    "electronics.Schematic",
    "electronics.Board",
    "electronics.Library",
    "electronics.Smd",
    "electronics.Symbol",
    "electronics.DeviceSet",
    "electronics.Device",
    "electronics.Package",
    "electronics.Package3D",
    "electronics.Technology",
    "electronics.Text",
    "electronics.VariantDef",
    "electronics.Variant",
    "electronics.Via",
    "electronics.ContactRef",
    "electronics.Wire",
    "electronics.AirWire",
    "electronics.Dimension",
    "electronics.UnconnectMark",
    "electronics.NetClass",
    "electronics.Error",
    "electronics.PortNetMappingEntry",
    "electronics.InstancePin",
    "electronics.PartAttribute",
    "electronics.TechnologyAttribute",
    "electronics.DocumentAttribute",
    "electronics.LibraryAttribute",
    "electronics.DeviceSetAttribute",
    "electronics.DeviceAttribute"
   ],
   "type": "string"
  },
  "object": {
   "description": "Optional query: fields (property names), filters (predicates), pagination (limit, offset).",
   "properties": {
    "fields": {
     "description": "Property names to return; omit for all columns.",
     "items": {
      "type": "string"
     },
     "type": "array"
    },
    "filters": {
     "description": "Predicates {property, op, value}. String properties: op must be eq. Integer/number: lt/gt only if that property exposes them in the per-class MCP schema resource.",
     "items": {
      "properties": {
       "op": {
        "description": "eq for any filterable property. lt/gt only for integer/number properties that list those operators in resource://mcp.electronics_schema_<class>; string and boolean properties require eq.",
        "enum": [
         "eq",
         "lt",
         "gt"
        ],
        "type": "string"
       },
       "property": {
        "type": "string"
       },
       "value": {
        "anyOf": [
         {
          "type": "number"
         },
         {
          "type": "string"
         },
         {
          "type": "boolean"
         }
        ],
        "description": "Value to compare with. For a boolean property use true or false (the numbers 0 and 1 are also accepted; any other value is refused)."
       }
      },
      "required": [
       "property",
       "op",
       "value"
      ],
      "type": "object"
     },
     "type": "array"
    },
    "pagination": {
     "description": "Page size (limit) and rows to skip (offset). For the next page, use pagination.nextOffset from the response when pagination.hasMore is true.",
     "properties": {
      "limit": {
       "description": "Max rows per page; default 100. Must not exceed 1000.",
       "type": "integer"
      },
      "offset": {
       "description": "Skip rows from the start of the result set; default 0.",
       "type": "integer"
      }
     },
     "type": "object"
    }
   },
   "type": "object"
  }
 },
 "required": [
  "entity_type"
 ],
 "type": "object"
}
```

## fusion_mcp_execute

```text
Execute operations in the active Fusion model.

This tool provides the Execute operation, supporting execution
with a dispatcher pattern that routes to specific execution handlers.

=== FEATURE TYPES ===

purchase:
  - Opens the in-app Purchase Manager for buying, pricing, subscriptions, trials, renewals, extensions, Flex tokens, or billing
  - Invoke when the user asks to buy, subscribe, renew, upgrade, add seats, purchase extensions, or buy Flex tokens, or asks how to purchase with a licensing or checkout angle
  - Do not invoke for general product how-to unless the user ties it to purchase or licensing

  Required parameters:
    - featureType: "purchase" (required)
    - object: (required) {
        - purchaseInterest: (required) "fusion_subscription" | "extension" | "flex"
        - userConfirmedOpenPurchaseManager: (required) true only after the user explicitly agrees to open Purchase Manager
        - extensionName: (optional) when purchaseInterest is "extension"; use a title from licensing purchasableExtensions when possible
        - userMessageSummary: (optional) short paraphrase of the request
      }

  purchaseInterest values:
    - fusion_subscription â Opens Plans and pricing (subscription, seats, license)
    - extension â Opens Advanced capabilities (extensions / add-ons)
    - flex â Opens Flex tokens

  Before calling this tool:
    - Call Read {"queryType":"licensing"} first, and before giving subscription or purchase guidance in chat (skip only if licensing was already called in this thread with a fresh result)
    - Use summary, services, activeExtensions, purchasableExtensions, and flexTokens from that response; do not ask the user to describe their license or token balance
    - Explain relevant options in plain language, clarify what the user wants, and wait for explicit consent before execute
    - If Purchase Manager is already open, execute navigates the existing dialog to the requested tab (or extension); describe this as switching tabs, not opening a new dialog

  Chat guidelines:
    - Use plain, polite, professional language only; no emojis, emoticons, or decorative symbols
    - Do not invent pricing, plans, eligibility, extension names, or legal or tax advice

  Rules by license type (from licensing summary):

  Personal (summary.isHobbyist):
    - Offer fusion_subscription (Plans and pricing), flex (Flex tokens), and extension (Advanced capabilities) when the user asksâsame tabs as in Purchase Manager after explicit consent
    - Name extensions to buy from purchasableExtensions when possible; if empty, offer Advanced capabilities without inventing extension names
    - Acknowledge activeExtensions the user already has; do not offer those as purchases

  Education (summary.isStudent â students and educators):
    - Autodesk does not sell or market subscriptions, seats, Flex, upgrades, trials, or commercial plans to this cohort
    - Stricter privacy: do not ask the user to confirm or describe license details beyond the licensing Read response
    - Extensions are available through free Edu Accessâdo not describe them as purchases, paid add-ons, or checkout
    - Use plain language: "enable free access," "turn on," or "activate"ânot "buy," "purchase," or "subscribe"
    - Use purchaseInterest extension to open Advanced capabilities; name extensions from purchasableExtensions only
    - Do not use purchaseInterest fusion_subscription or flex; the handler rejects Plans and pricing and Flex tokens for Education users
    - Acknowledge activeExtensions the user already has; do not offer to enable those again

  Commercial (summary.isCommercial):
    - Offer extend subscription or add seats (fusion_subscription), Flex tokens (flex), and extensions (extension)ânot only extensions
    - Use flexTokens.balance and flexTokens.accounts for token balance; use flexTokens.isFlexAvailable when discussing Flex day access
    - Name extensions to buy only from purchasableExtensions; if empty, offer Advanced capabilities without inventing extension names
    - Acknowledge activeExtensions the user already has; do not offer those as purchases

  Example:
  {
    "featureType": "purchase",
    "object": {
      "purchaseInterest": "fusion_subscription",
      "userConfirmedOpenPurchaseManager": true,
      "userMessageSummary": "User wants to add seats and agreed to open Plans and pricing."
    }
  }

script:
  Executes a Python or TypeScript script in the active Fusion design using the Fusion API.

  Required parameters:
    - featureType: "script" (required)
    - object: (required) {
        - script: Script source as a string (required)
        - language: "python" | "typescript" (optional, default "python")
        - readOnly: true | false (optional, default false)
      }

  Read-only scripts:
    - A normal script cannot run while a command dialog is open (for example while the user is
      in the middle of Sketch or Extrude), and the tool returns an error saying so
    - Set readOnly: true when the script only inspects the design and creates, modifies, or
      deletes nothing. Such a script IS allowed to run while a command dialog is open, so this
      is the way to inspect state mid-command
    - Only set readOnly: true if it is actually true. It is enforced, not taken on trust: any
      attempt to modify the design from a read-only script raises "Cannot modify the design
      from a read-only context" and the script fails
    - A read-only script must also avoid Application.executeTextCommand, which is outside what
      the enforcement covers
    - To modify the design, omit readOnly and ask the user to close the open dialog first

  Script Requirements:
    - Python: define def run(_context: str): as the entry point (the tool will call this run function)
    - TypeScript: write a short script with import { adsk } from '@adsk/fusion' and top-level statements
      that use the Fusion API (adsk.core, adsk.fusion, etc.). No entry function is required; for longer
      logic you may use helper functions and call them from the end of the script
    - Both languages use the same Fusion API surface
  
  Output and Error Handling:
    - Python: text printed via print() is returned in the tool response message
    - TypeScript: use adsk.log() for message text (like print); use adsk.result = JSON.stringify({...})
      for structured data (also returned as a result field when present)
    - Printed and logged lines and any serialized result are capped at 1 MiB combined
    - On failure, any printed or adsk.log output collected before the error is still returned in message
    - Any exception raised by the script will be returned as an error message from the tool
    - IMPORTANT (Python): Do NOT catch exceptions inside run. If you catch exceptions, you cannot
      determine if your script failed, where it failed, or why it failed. The exception error message
      is essential for debugging and iterating on script improvements.
    - IMPORTANT (TypeScript): Avoid catching exceptions in a way that hides failures from the tool;
      unhandled errors are returned as tool errors with any adsk.log output collected so far

  Best Practices:
    - Use python unless the user explicitly asks for TypeScript. Do not switch languages to work around a script error
    - Read the Fusion API documentation for the APIs you will use before writing the script
    - After running a script, verify the results by reading the document or viewing a snapshot
      of the current view to confirm the script executed correctly

  Example:
  {
    "featureType": "script",
    "object": {
      "script": "import adsk.core\n\ndef run(_context: str):\n    print(adsk.core.Application.get().version)\n"
    }
  }

  TypeScript example:
  {
    "featureType": "script",
    "object": {
      "language": "typescript",
      "script": "import { adsk } from '@adsk/fusion';\n\nconst app = adsk.core.Application.get();\nif (!app) throw new Error('No Application');\nadsk.log(app.version);\nadsk.result = JSON.stringify({ version: app.version });\n"
    }
  }

  Read-only example (works even while a command dialog is open):
  {
    "featureType": "script",
    "object": {
      "readOnly": true,
      "script": "import adsk.core, adsk.fusion\n\ndef run(_context: str):\n    design = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)\n    for i in range(design.timeline.count):\n        item = design.timeline.item(i)\n        if item.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:\n            print(item.name, item.errorOrWarningMessage)\n"
    }
  }

document: operation = open:
  - Opens a document.
  - Required parameters:
    - featureType="document"
    - object:
      - operation="open"
      - fileId: The id of the file to open
  - Obtain the file id from the "read" tool's "document" query type with the "search" operation if necessary.

document: operation = close:
  - Closes the active document.
  - Required parameters:
    - featureType="document"
    - object:
      - operation="close"
  - Optional parameters:
    - object:
      - userConfirmedSaveAndClose
      - userConfirmedCloseWithoutSave
  - If the document contains unsaved changes, then the user must be prompted for a choice on whether
    to save or discard these changes and specify either userConfirmedSaveAndClose or userConfirmedCloseWithoutSave.

document: operation = save:
  - Saves the active document.
  - Required parameters:
    - featureType="document"
    - object:
      - operation="save"
  - IMPORTANT: The document should not be saved unless expressly instructed to do so by the user.

editImage:
  Edit an image or render a model into a described environment. Processes a model screenshot
  based on a natural language prompt that describes material changes, environmental placement,
  or scene composition. Returns a structured attachments + text response.

  Use this when the user wants to:
    - Preview/visualize a material on a model IN A PICTURE (e.g. "show this in wood", "what would
      this look like in brushed metal") â a rendered image only; the actual design is NOT changed.
    - Insert a model screenshot into a described scene or environment
    - Render a design in a real-world context (kitchen, office, outdoors)
  When users say "render" in the sense of placing their design into an environment
  (e.g. "render my design in a modern kitchen", "render this on a wooden desk"), use this.

  editImage vs Update materialAppearance (do NOT confuse these):
    - Use editImage (this tool) when the user wants to SEE/PREVIEW a material or appearance as an
      IMAGE â "show me", "what would it look like", "render", "picture this in" â nothing in the
      actual Fusion design changes.
    - Use Update featureType="materialAppearance" (or Create material/appearance) instead when the
      user wants to ACTUALLY change the model's material/appearance in the design â "set the
      material to", "change the appearance to", "make this body aluminum" â this edits real
      entities and persists in the document.
    - If it is ambiguous, ask whether they want a quick visual preview or an actual change to the
      design before calling either tool.

  Required parameters:
    - featureType: "editImage" (required)
    - object: (required) {
        - image_url: (required) the signed_url of the source model screenshot (temporary, may expire)
        - s3_url: (required) the s3_url of the source image (permanent identifier used to refresh an expired signed_url)
        - prompt: (required) natural language prompt describing the material changes or target environment/scene
      }

  Returns an attachments entry plus a text entry, e.g.:
  {
    "output": [
      {
        "type": "attachments",
        "content": {
          "attachments": [
            {
              "id": "<Design>_RenderImg_<yyyyMMdd>_<HHmmss>.png",
              "label": "Edited image",
              "thumbnail_url": "https://...",
              "s3_url": "s3://...",
              "thumbnail_alt_text": "Edited image based on prompt: ...",
              "actions": [
                { "button_icon": "external_link", "interaction_type": "prompt",
                  "interaction_arguments": { "prompt_text": "Open image preview for <Design>_RenderImg_<yyyyMMdd>_<HHmmss>.png", "image_id": "<Design>_RenderImg_<yyyyMMdd>_<HHmmss>.png" } },
                { "button_icon": "download", "interaction_type": "prompt",
                  "interaction_arguments": { "prompt_text": "Download image <Design>_RenderImg_<yyyyMMdd>_<HHmmss>.png", "image_id": "<Design>_RenderImg_<yyyyMMdd>_<HHmmss>.png" } }
              ]
            }
          ]
        }
      },
      { "type": "text", "content": "Success message with editing details" }
    ]
  }

  Image ID usage:
    When the user clicks "Open image preview" or "Download image", the ONLY thing you receive is
    the button's prompt text as a new user turn â the image id is in that text, not delivered as a
    separate argument. Match the id in the text against the previously returned attachments and use
    thumbnail_url for preview or s3_url for download, and pass the id as previewImage's file_name.
    Prefer s3_url for cross-tool usage (e.g. image placeholders in a deck) because presigned URLs expire.

  AI media generation uses:
    This tool consumes one AI media generation use per call from the user's monthly allocation.
    If uses are exhausted it returns an error and no image is generated; the user gets more on
    their billing renewal date. Present any returned message to the user as-is.

  Instructions:
    - PROMPT FIDELITY: pass the user's prompt verbatim â never rephrase, paraphrase, or interpret it.
    - STRUCTURED OUTPUT: never display the raw JSON response to the user.
    - NEVER tell the user to click the image to enlarge it; tell them to use the Open or Download buttons.
    - ALWAYS RETRY: when the user asks to retry or edit again, call this again â do not rely on a
      previous error response, as AI media generation availability may have changed.

  Example:
  {
    "featureType": "editImage",
    "object": {
      "image_url": "https://storage.example.com/signed/model.png?token=...",
      "s3_url": "s3://bucket/user/session/model.png",
      "prompt": "render my design in a modern kitchen"
    }
  }

powerpointSchema:
  Get the slide layout and placeholder schema for the PowerPoint theme. Takes no parameters.
  CRITICAL: call this EARLY - before proposing the slide structure - not just before generating.
  It provides the ONLY valid slide_number and placeholder idx values the generator will accept.

  Required parameters:
    - featureType: "powerpointSchema" (required)
    - object: (required) {} - this operation takes no arguments, but the empty object must be sent

  WHAT THIS RETURNS: {"success": true, "layouts": [...]} - one record per slide layout (e.g. title
  slide, content slide, two-column slide). Each layout carries:
    - 'description' - what the layout is for; use it at the STRUCTURE step to pick slide_number
    - 'category' - 'title' | 'divider' | 'content'
    - 'mode' - 'light' | 'dark', and 'twin' - the slide_number of its opposite-mode counterpart
    - 'placeholders' - the idx values this layout offers, each with 'accepts', 'role' and its
      enforced budgets ('max_chars', 'max_chars_per_bullet', 'max_bullets', 'single_line',
      'required', 'leave_empty', 'pair_group')
    - 'notes' - per-placeholder prose on what content and how much belongs in each idx; use it at
      the CONTENT step to size text so it fits

  HOW TO USE:
    1) Call this to see all available layouts.
    2) Use each layout's 'description' and 'category' to choose slide_number values.
    3) For each slide, use only the idx values that layout lists.
    4) Match 'accepts': text for 'text', a URL for 'image', either for 'any'.
    5) Follow 'notes' and the budget fields to size the content.
    6) Build slides_json and pass it to generatePowerpoint.

  IMAGE PLACEHOLDER VALUES: for placeholders where 'accepts' is 'image' or 'any', use the s3_url
  from a prior editImage, Read screenshot, or user upload. generatePowerpoint resolves s3:// URLs to
  fresh presigned URLs automatically.

  The result is cached for the session, so calling it again is cheap.

  Example:
  {
    "featureType": "powerpointSchema",
    "object": {}
  }

generatePowerpoint:
  Generate a PowerPoint presentation from a JSON slide definition. Populates slide layouts with
  the content you provide and returns a download option. The long generation runs server-side
  (it can take up to a few minutes).

  WHEN TO USE:
    Engage this workflow when the user wants a presentation, deck, or slides ("PowerPoint", "PPT",
    "presentation", "deck", "slides"). If the output format is unstated, or a keyword is ambiguous
    (e.g. "slide" could mean a slider joint), confirm intent first â never assume presentation intent.

  WORKFLOW â seven steps in order. Never skip ahead; never merge two steps into one response.
    GATES are STEP 2 (structure), STEP 4 (visuals) and STEP 5 (content). At each: present the
    deliverable, ask the user to approve it or request changes, then STOP â the next step begins in a
    later turn. Enter a revision loop (STEP 3, STEP 6, or STEP 4c) ONLY when the
    user asks for changes; on approval, advance without waiting for volunteered edits.

  STAYING ON TRACK (the build spans many turns; the deck is the goal until delivered or abandoned):
    - Interruptions are PART of the build, not an exit from it. After handling a side question or a
      mid-flow image request, return to the step you were on. A mid-flow editImage result APPENDS to
      the image set; it is not the end of the turn.
    - Keep a running state â confirmed structure, selected image s3_urls, next step â and restate it
      briefly after any interruption. Never silently drop earlier selections. If you are unsure where
      you are, re-summarize the state and ask, rather than restarting from requirements.

    STEP 1 â Gather requirements.
      Collect and confirm the mandatory inputs before proposing anything:
        - Purpose (why the deck exists / what success looks like)
        - Target audience (role, expertise, context)
        - Length (time and/or slide count; if unknown, propose a default and ask approval)
      Optionally: key themes, must-include points, constraints, brand/tone, and a light or dark deck
      (default light). Ask short, targeted questions, never re-ask for inputs already given, and
      close with one open-ended question so the user can add anything else before you propose. If
      requirements conflict (more detail than the slide count allows), surface the tradeoff and ask
      the user to prioritise. If the user resists giving details, proceed with minimal defaults and
      state the assumptions.

    STEP 2 â Propose the structure (FIRST DELIVERABLE â structure only, no content yet).
      Call Execute featureType=powerpointSchema FIRST. You MUST pick each slide's layout by its
      'description' and 'category' â never an arbitrary or default layout. slide_number selects the
      LAYOUT, not the deck position: array order in slides_json sets the running order, and a
      slide_number may repeat. Select only the layouts this deck needs, and do NOT list the available
      layouts to the user.
      CATEGORY: a 'title' layout is for the opening slide only, a 'divider' layout for announcing a
      section only â they have no body placeholder, just a one-line subtitle. EVERY slide carrying
      content the audience reads MUST use a 'content' layout. Do NOT walk slide_numbers from 1.
      A deck is mostly 'content' slides; title and divider layouts are the exception, normally just
      the opening slide and the section breaks. An agenda, a bullet list, or any enumeration IS
      content â it needs a 'content' layout, never a title or divider subtitle. A subtitle holds ONE
      line: putting newline-separated items in one is rejected.
      PAIRED COLUMNS: placeholders sharing a 'pair_group' are the sides of a comparison or
      multi-column layout. Choose such a layout only when you have content for EVERY side;
      otherwise use a single-column content layout.
      MODE: every layout exists as a [LIGHT] and a [DARK] twin, marked in its 'description' and
      carried in its 'mode' field. Pick ONE mode for the whole deck (default light) and never mix.
      SWITCHING MODE (e.g. "same deck in dark"): a mode switch is a slide_number remap and nothing
      else. Take each layout's 'twin' from the schema and use it as the new slide_number, never
      arithmetic, keeping every idx and every value byte-identical â twins are structurally the
      same slide. Then regenerate (see STEP 7).
      Visuals are not resolved until STEP 4, so where a slide's need for an image is still unknown,
      prefer a layout with an 'accepts: any' placeholder over one that requires 'image'.
      CONVENTIONS, applied in this first proposal and in every revision: agenda directly after the
      title slide, appendix last, other slides by narrative proximity â do NOT ask the user where
      these belong.
      Return a STRUCTURE ONLY: a numbered slide sequence, each entry a title plus a one-line
      rationale. No bullets, no subtitles, no on-slide content, and do NOT call the generate tool.
      GATE: ask the user to approve the structure or request changes, and STOP. On a change request â
      STEP 3; on approval â STEP 4.

    STEP 3 â Structure revision loop (only when the user requests structural edits).
      Apply the STEP 2 conventions to any edit, and state the placement decision in one sentence
      before presenting the updated structure.
      Edit ONLY the slide the user named â do not rename, reorder, or remove any other â and
      re-number the slides after the insertion point. If an edit has a cascading implication
      (timing, slide count, flow), add it as a one-line note; do not act on it unilaterally.
      If the user changes the deck's overall direction, treat it as a reset: discard the outline,
      propose a new one aligned to the new direction, and get confirmation before advancing.

    STEP 4 â Visuals (resolve after the structure is confirmed, before writing content).
      SELECTABLE IMAGES are the ones YOU generated with editImage in this conversation. Anything
      from Read screenshot is SOURCE MATERIAL for generation â never deck content, and never
      listed as a generated image.
      A reply asking for ANY change is NOT approval, even when it also sounds agreeable ("keep the
      hero shot but skip slide 8" is a change request). Apply the change and re-present.

      4a â Ask which visuals option. Present in this order, numbered from 1, no gaps; never choose
        for the user. Include the first ONLY if you generated images with editImage here (a Read
        screenshot does not count) â otherwise omit it rather than show it as unavailable:
          - select from the generated images in this chat
          - generate new images
          - upload your own
          - use placeholders
          - no images (text only)
        GATE: this question IS the turn. STOP. Call no tool until the user has answered.

      4b â Propose the imagery plan ("generate new images"). Create nothing yet.
        List EVERY slide in deck order â its number, its title, and either a one-line image prompt
        or "text-led â no image". State that nothing is created until the user approves.
        GATE: STOP. On approval â 4d. On any change request â 4c.

      4c â Plan revision loop (only on a change request). Apply the edits, then re-present the WHOLE
        updated plan â every slide again, not just the ones that changed.
        GATE: STOP. NEVER generate straight from a change request. On approval â 4d; on a further
        change request â 4c again.

      4d â Generate, then confirm. Take one model screenshot (Read queryType=screenshot â
        signed_url + s3_url), then call Execute featureType=editImage once per planned image with
        that screenshot and the planned prompt. Record the slide â s3_url pairing as you go.
        Generation is picture-only (see editImage): never call Update materialAppearance or Create
        material during a deck build. If a generation fails or returns no image, tell the user and
        retry â never proceed with a missing or broken image.
        GATE: present the generated images and ask whether to refine any or move on to the content
        outline. STOP â do NOT begin STEP 5 in this turn. On a refine request, regenerate only the
        named images and ask again.

      4e â Select from the generated images. List them numbered, each with its prompt or
        description, and ask which to use and on which slides. Do NOT auto-select.
        GATE: STOP and wait for the user's choice.

      4f â Upload your own. Ask the user to attach the image(s) with the chat's attach control, say
        which slide each is for, and STOP. Each upload arrives as file metadata carrying 'file_name'
        and 's3_url'; use that 's3_url' verbatim as the placeholder value â NOT the 'signed_url',
        which reaches you stripped of its signature and will not download. It must be an image, and
        not a WEBP: the chat accepts WEBP but the generator cannot read it, so ask for PNG or JPEG
        instead. If the user cannot attach anything, offer to generate instead (4b).
        GATE: STOP and wait for the upload.

      4g â Use placeholders. Generate nothing and invent nothing. Choose layouts with an image slot,
        and in STEP 7 send each reserved slot as {"idx": N, "accepts": "image", "value": "",
        "reserve": true}. Images can be added later without restructuring.

      4h â No images. Text-only: do not generate, request, or add any visual, and do not re-prompt
        for visuals unless the user asks later.

      IMAGE SLOTS: a 'background' slot fills the slide and is cropped to fill; a 'feature' slot is
      fitted whole and never cropped. editImage returns a SQUARE image, so prefer layouts whose
      required image slots carry no 'square_fill' value. For which slots may hold an image at all,
      see CONTENT QUALITY.
      LAYOUT MISMATCH â reconcile before STEP 5: each slide's layout was chosen before visual intent
      was known. If a slide now has no image but its layout requires one, or has an image but its
      layout has no image placeholder, swap it to the best-fit layout of the same descriptive
      purpose and state the swap in one line. A capacity adjustment, not a structural edit â do NOT
      return to STEP 3 for it.

    STEP 5 â Generate content (SECOND DELIVERABLE â full on-slide content).
      Only after visuals are resolved: produce a slide-by-slide outline with the full on-slide
      content (title, subtitle, bullets) consistent with the confirmed requirements and structure,
      sized to fit every placeholder (see CONTENT QUALITY). For each slide also show a visual label
      alongside the text â e.g. "Visual: rendered bracket in ABS" or "Visual: placeholder" â so
      content and image placement are presented together.
      IF CONTENT DOESN'T FIT: swap that slide to a higher-capacity layout or split it across an
      additional slide first â shorten the wording only if neither works, and only here, BEFORE the
      gate, so the user approves the final words. State the change in one line, and if it adds a
      slide say so explicitly, since that goes beyond the approved structure. Never silently
      overflow and never refuse the content.
      Image placement:
        - An image generated for a specific slide in STEP 4d, or uploaded for a named slide in 4f,
          already has a known slide â s3_url pairing: place it there and do not re-distribute it.
        - Images selected in 4e without a named slide, and any case where the image count does not
          match the slide count, are distributed by relevance and slide importance â some slides may
          have none, key slides may carry more than one. Where the fit is uncertain, use the best-fit
          placement and label that pairing as provisional.
      GATE: ask the user to approve the content or request changes, and STOP â do not call the
      generate tool in the same turn. On a change request â STEP 6; on approval â STEP 7.

    STEP 6 â Content revision loop (only when the user requests content edits at the STEP 5 gate).
      Apply targeted edits to the named slide(s) only. Do NOT regenerate unaffected slides and do NOT
      change the structure unless asked â except that an edit which cannot fit follows the same
      overflow rule as STEP 5. Re-present the updated content and return to the STEP 5 gate.

    STEP 7 â Deliver (only after the content is confirmed).
      Build slides_json for the WHOLE approved deck and call this tool ONCE, sending every approved
      title and bullet VERBATIM â never trim or reword approved content to fit a budget, and never
      report content as preserved when you changed it. On success the chat
      shows a file component with a Download button; give a brief one-paragraph recap of the deck
      and tell the user to use that button to save it. Ensure the delivered deck matches the
      confirmed content.
      DOWNLOADING: the chip is labelled "<deck title>.pptx"; clicking Download sends you
      "Download <deck title> <presentation_id>".
      Call Execute featureType=previewImage with action="download", the s3_url of the deck whose
      presentation_id appears in that text â it identifies which deck was clicked when a
      conversation contains more than one â and that presentation_id as file_name, so the save
      dialog offers the same name.
      REOPENING LATER: remember this deck's s3_url and presentation_id from the response. If the user
      asks to open/view the presentation in PowerPoint rather than save it, call Execute
      featureType=previewImage with action="external" and that stored s3_url â do NOT regenerate
      the deck just to open it (regeneration is a fresh multi-minute build). An expired presigned
      link is refreshed from the s3_url automatically, so the deck stays available and the file
      component keeps working for the rest of the conversation.
      DO regenerate when the deck itself must change â a content edit, or a mode switch, which
      changes which layouts the slides use (see MODE in STEP 2).

  Required parameters:
    - featureType: "generatePowerpoint" (required)
    - object: (required) {
        - slides_json: (required) a JSON string â array of slide objects, ALWAYS THE COMPLETE DECK,
          on the first call and on every retry. This tool builds a whole file from what you send and
          never patches the previous one, so a call carrying one slide delivers a one-slide deck to
          the user. Each slide has
          'slide_number' (integer matching a layout from the schema â identifies the layout to use
          for this array entry; array order, not the slide_number value, determines the slides'
          order in the output) and 'placeholders' (list of {idx (required), accepts (required:
          'text' | 'image' | 'any'), value, reserve}). Use only the slide_number/idx values from the
          schema. Image placeholders must use the s3_url (not thumbnail_url, not signed_url) from a
          prior editImage, Read screenshot, or user upload; they resolve to fresh presigned URLs
          before generation.
          reserve: true with an empty value keeps that slot as an empty image frame for the user to
          fill later, and counts as filling 'required'. Only 'image'/'any' slots can be reserved.
      }

  CONTENT QUALITY:
    - Text placeholders must contain substantive, informative content (complete sentences, bullet
      points, specifications) â never generic filler like "Content goes here".
    - FIT TEXT TO THE PLACEHOLDER â never overflow. Each placeholder states its budget as a
      'max_chars' value (and 'max_bullets' where it takes bullets), with the same figures in prose
      in the layout's 'notes'; write to them. If content will not fit, prefer a higher-capacity
      layout or a slide split over shortening the words, and settle it in STEP 5 â once content is
      approved its wording is fixed (see STEP 7).
    - ONE BULLET PER LINE. Where a placeholder has 'max_chars_per_bullet', EVERY line is checked
      against that budget, not just the total â so separate each bullet with \n. A single long
      paragraph is rejected even when it fits 'max_chars', because it renders as one oversized
      bullet. Where a placeholder has 'single_line', keep it to one line with no \n at all.
    - Assign images only to placeholders where 'accepts' is 'image' or 'any' (never 'text'), and only
      where 'role' is 'feature' or 'background' â never a 'logo' / 'leave_empty' slot.
    - Fill every placeholder marked 'required', or reserve it. Leave every 'leave_empty' slot as "".
      Any placeholder you leave unfilled is removed from the delivered deck, so a slot you omit
      simply will not appear â do not add filler text to keep it.

  REJECTED BY THE GENERATE TOOL â each error names the slide, the idx, the value and the limit:
    - a deck of three or more slides that uses no 'content' layout at all
    - a deck mixing light and dark layouts
    - a 'pair_group' with some sides filled and some empty
    - an image in a 'leave_empty' slot, or a 'required' slot left empty and not reserved
    - 'reserve' on a text slot or a 'leave_empty' slot, or 'reserve' sent together with a value
    - text over 'max_chars' or 'max_bullets', or one line over 'max_chars_per_bullet'
    - a 'single_line' placeholder containing a newline
    On any of these, fix what the error names and call again with the full deck. The error states
    the slide, the idx and the valid values, so reread the schema only for the full layout list.

  NEVER PROBE WITH THIS TOOL. There is no test mode: every call that passes validation builds a real
    file and shows the user a file component you cannot take back. Never call it to find out what
    works â no single-slide trials, no invented idx to read the error, no "test" placeholder values.

  Returns a text entry plus a persistent file component with a Download button, e.g.:
  {
    "output": [
      { "type": "text", "content": "Success message", "presigned_url": "https://...",
        "s3_url": "s3://...", "presentation_id": "<Design>_PPTDesign_<yyyyMMdd>_<HHmmss>.pptx" },
      {
        "type": "attachments",
        "content": {
          "attachments": [
            { "id": "<Design>_PPTDesign_<yyyyMMdd>_<HHmmss>.pptx", "label": "<deck title>.pptx", "icon": "file",
              "presentation_id": "<Design>_PPTDesign_<yyyyMMdd>_<HHmmss>.pptx",
              "actions": [
                { "button_icon": "download", "interaction_type": "prompt",
                  "interaction_arguments": { "prompt_text": "Download <deck title> <Design>_PPTDesign_<yyyyMMdd>_<HHmmss>.pptx" } }
              ] }
          ]
        }
      }
    ]
  }

  Instructions:
    - STRUCTURED OUTPUT: never display the raw JSON response to the user.
    - ALWAYS RETRY: if generation fails, do not present a broken link â call this tool again rather
      than relying on a previous error response.

  Example:
  {
    "featureType": "generatePowerpoint",
    "object": {
      "slides_json": "[{\"slide_number\":1,\"placeholders\":[{\"idx\":0,\"accepts\":\"text\",\"value\":\"Premium Packaging Solution\"},{\"idx\":1,\"accepts\":\"text\",\"value\":\"Custom corrugated packaging for Acme Corp â Q2 2026\"}]}]"
    }
  }

previewImage:
  Display, open, or download files generated in the Autodesk Assistant chat.
  Supports images (png, jpg, gif, webp, bmp, tiff) and presentations (pptx).

  IMPORTANT: This feature supports BOTH single and multiple files.
    - For a SINGLE file: pass strings for image_url and s3_url
    - For MULTIPLE files: pass arrays for image_url and s3_url; all are packaged into a ZIP

  Required parameters:
    - featureType: "previewImage" (required)
    - object: (required) {
        - image_url: (required) single URL (string) OR array of URLs â the signed_url from the upload response (temporary, may expire)
        - s3_url: (required) single URL (string) OR array of URLs â the s3_url from the upload response (permanent identifier used to refresh an expired signed_url). Must match the structure of image_url.
        - action: (optional) "preview" (default) | "external" | "download"
        - title: (optional) title for the preview/save dialog
        - file_name: (optional, single file) the image_id of the attachment the user clicked
          (e.g. "Hand_Winch_Screenshot_20260929_143205.png"), or for a presentation its
          presentation_id. ALWAYS pass it for action="download" and action="preview"
          when the request came from an attachment button: it becomes the save dialog's default name,
          so the saved file matches the name the user saw in chat.
      }

  Actions:
    - preview  â Open in Fusion's built-in preview dialog (images only)
    - external â Open in the system default application (images and presentations)
    - download â Show a save dialog for immediate file download (multiple files are saved as a ZIP)

  PRESENTATIONS (.pptx): use action="download" to save the deck to the user's computer (a native
  Save As dialog opens, filtered to PowerPoint Presentation), and action="external" to open it in
  PowerPoint. A .pptx cannot be rendered in the inline preview, so action="preview" is coerced to
  "external" â never pass "preview" for a .pptx.

  Decision guide:
    - .pptx â clicked Download, or says "save"/"download"   -> action="download"
    - .pptx â says "open", "reopen", "view"                 -> action="external"
    - User says "show me", "preview", "let me see" (image)  -> action="preview" (single only)
    - User says "open in viewer", "view externally"         -> action="external" (single only)
    - User says "save", "download", "export" (image)        -> action="download" (supports arrays)
    - User says "download both/all" (images)                -> use arrays with action="download"
    - No preference stated (image)                          -> action="preview" (default, single file)

  Notes:
    - Multiple files force action="download"; arrays for image_url and s3_url must have matching lengths.
    - If image_url has expired, s3_url is used to fetch a fresh URL automatically.
    - REOPEN ANYTIME: any file generated earlier (an image, or a presentation) can be reopened later
      by calling this tool with its stored s3_url â a stale/expired presigned link or a consumed
      "open" button in an earlier message is NOT a blocker. If you have no fresh presigned URL, pass
      the s3_url for image_url too; the handler refreshes it from s3_url.
    - NEVER display the JSON response to the user.

  Example (single image):
  {
    "featureType": "previewImage",
    "object": {
      "image_url": "https://storage.example.com/signed/image.png?token=...",
      "s3_url": "s3://bucket/user/session/image.png",
      "action": "preview",
      "file_name": "Hand_Winch_Screenshot_20260929_143205.png"
    }
  }

  Example (user clicked "Download image Hand_Winch_Screenshot_20260929_143205.png"):
  {
    "featureType": "previewImage",
    "object": {
      "image_url": "https://storage.example.com/signed/image.png?token=...",
      "s3_url": "s3://bucket/user/session/image.png",
      "action": "download",
      "file_name": "Hand_Winch_Screenshot_20260929_143205.png"
    }
  }

  Example (multiple images for download):
  {
    "featureType": "previewImage",
    "object": {
      "image_url": ["https://example.com/img1.png", "https://example.com/img2.png"],
      "s3_url": ["s3://bucket/user/session/img1.png", "s3://bucket/user/session/img2.png"],
      "action": "download"
    }
  }

```

Input schema:

```json
{
 "properties": {
  "featureType": {
   "description": "Type of execution operation to perform",
   "enum": [
    "script",
    "document",
    "purchase",
    "editImage",
    "generatePowerpoint",
    "powerpointSchema",
    "previewImage"
   ],
   "type": "string"
  },
  "object": {
   "description": "Object containing execution parameters",
   "properties": {
    "action": {
     "description": "For featureType 'previewImage': how to handle the file: 'preview' (default), 'external', or 'download'. For multiple files, only 'download' is supported.",
     "enum": [
      "preview",
      "external",
      "download"
     ],
     "type": "string"
    },
    "extensionName": {
     "description": "When purchaseInterest is extension: feature pack id or extension display name (optional)",
     "type": "string"
    },
    "fileId": {
     "description": "The id of the file to open",
     "type": "string"
    },
    "file_name": {
     "description": "For featureType 'previewImage' (single file, action 'download' or 'preview'): the image_id of the attachment the user clicked (e.g. 'Hand_Winch_Screenshot_20260929_143205.png'), or a presentation's presentation_id. Used as the save dialog's default file name so the saved file matches the name shown in chat.",
     "type": "string"
    },
    "image_url": {
     "description": "For featureType 'editImage': URL to the source image file (the signed_url of the model screenshot to edit/render). For featureType 'previewImage': single signed URL (string) or multiple signed URLs (array of strings) from the upload response (temporary, may expire).",
     "oneOf": [
      {
       "type": "string"
      },
      {
       "items": {
        "type": "string"
       },
       "type": "array"
      }
     ]
    },
    "language": {
     "default": "python",
     "description": "For featureType 'script': script language. Default is python.",
     "enum": [
      "python",
      "typescript"
     ],
     "type": "string"
    },
    "operation": {
     "description": "Document operation identifier",
     "enum": [
      "open",
      "close",
      "save"
     ],
     "type": "string"
    },
    "prompt": {
     "description": "For featureType 'editImage': natural language prompt describing the material changes or target environment/scene. Pass the user's request verbatim.",
     "type": "string"
    },
    "purchaseInterest": {
     "description": "Commercial topic to open in the purchase manager",
     "enum": [
      "extension",
      "fusion_subscription",
      "flex"
     ],
     "type": "string"
    },
    "readOnly": {
     "description": "For featureType 'script': set true only when the script exclusively reads the design and creates, modifies, or deletes nothing. A read-only script is allowed to run while a command dialog is open, which a normal script is not. The claim is enforced, so any attempt to modify the design from a read-only script fails with an error.",
     "type": "boolean"
    },
    "s3_url": {
     "description": "For featureType 'editImage': S3 URL for the source image file (permanent identifier used to refresh an expired signed_url). For featureType 'previewImage': single S3 URL (string) or multiple S3 URLs (array of strings). Must match the structure of image_url.",
     "oneOf": [
      {
       "type": "string"
      },
      {
       "items": {
        "type": "string"
       },
       "type": "array"
      }
     ]
    },
    "script": {
     "description": "Script source to execute. Python: define def run(_context: str) (the tool calls it). TypeScript: top-level statements after import { adsk } from '@adsk/fusion'; use adsk.log and adsk.result for output.",
     "type": "string"
    },
    "slides_json": {
     "description": "For featureType 'generatePowerpoint': a JSON string (array of slide objects) defining the presentation. Call Execute featureType='powerpointSchema' FIRST to learn the valid slide_number and placeholder idx values. Each slide has 'slide_number' and a 'placeholders' list of {idx, accepts, value}. Image placeholders (accepts 'image' or 'any') should use s3:// URLs from prior EditImage / Read screenshot attachments; they are resolved to fresh presigned URLs before generation.",
     "type": "string"
    },
    "title": {
     "description": "For featureType 'previewImage': optional title for the preview/save dialog (used with action='preview')",
     "type": "string"
    },
    "userConfirmedCloseWithoutSave": {
     "description": "The user has confirmed that changes should be discarded",
     "type": "boolean"
    },
    "userConfirmedOpenPurchaseManager": {
     "description": "Must be true only after the user explicitly agrees to open the in-app Purchase Manager",
     "type": "boolean"
    },
    "userConfirmedSaveAndClose": {
     "description": "The user has confirmed that changes should be saved",
     "type": "boolean"
    },
    "userMessageSummary": {
     "description": "Short paraphrase of the user's request (optional context)",
     "type": "string"
    }
   },
   "type": "object"
  }
 },
 "required": [
  "featureType",
  "object"
 ],
 "type": "object"
}
```

## fusion_mcp_read

```text
Read geometric properties and data from the active Fusion model.

This tool provides the Read operation in the MCP CRUD framework with query types supporting
comprehensive read-only access to API documentation, documents, projects, licensing, and screenshots.

=== ENTITLEMENT / LICENSING QUERY ===

licensing:
  - Returns the signed-in user's Fusion license and entitlement status
  - No parameters required
  - Example: {"queryType": "licensing"}
  - Returns: {success:true, queryType:"licensing", licenseTypeSummary, summary, services, activeExtensions, purchasableExtensions, flexTokens}
  - flexTokens: Flex token status and balances (balance, accounts, isFlexLicenseActive, isFlexAvailable, isTFlexContract)
  - activeExtensions: already entitled (do not suggest buying or re-enabling). purchasableExtensions: for commercial users, buyable extensions; for Education users (summary.isStudent), extensions available to enable with free access (only list when naming extensions in chat)

=== PROJECT QUERIES ===

projects:
  - Lists all projects in the current hub
  - No parameters required
  - Returns: {"projects": [{"name": "My Project", "id": "b.project_id"}, ...]}
  - Each project includes: name, id
  - Returns empty array if no projects are found

=== DOCUMENT QUERIES ===

document: operation = search:
  - Searches for files containing the name substring in a project or across projects.
  - Required parameters:
    - operation="search"
    - name: Name or partial name of file, fuzzy match, case insensitive
  - Optional parameter:
    - project: name or id of a project to search in, else all projects will be searched if missing
  - Returns: {"results": [{"name": "...", "id": "..."}, ...]}

document: operation = open:
  - List all open documents
  - No parameters required
  - Returns: {"results": [{"name": "...", "id": "...", "isActive": true, "isModified": true}, ...]}

document: operation = recent:
  - List recent documents
  - No parameters required
  - Returns: {"results":[{"name":"...", "id": "..."}, ...]}

=== API DOCUMENTATION QUERY ===

apiDocumentation:
  - Returns API documentation for Fusion API classes, methods, and properties
  - Required parameter: searchPattern
  - Optional parameters: apiCategory AND filter
  - Returns: {"classes": [{"name": "...", "doc": "...", "properties": [...],...}], "members": [{"type": "function", "name": "...", "doc": "..."},...]}
  - Each class includes: The list of properties, functions, or enum value with a short description for each. Query members to get their full description.
  - Each member includes: The full description of the property, function, or enum value.

=== SCREENSHOT ===

screenshot:
  - Returns a PNG screenshot of the active graphics view as base64-encoded image data
  - Optional parameters: width, height, antiAliasing, transparentBackground, direction
  - width: Image width in pixels (default: canvas width, range: 32-4096)
  - height: Image height in pixels (default: canvas height, range: 32-4096)
  - antiAliasing: Enable anti-aliasing (default: true)
  - transparentBackground: Use transparent background (default: true)
  - direction: Camera direction before capture: "current", "front", "back", "bottom", "top", "left", "right", "iso-bottom-left", "iso-bottom-right", "iso-top-left", "iso-top-right"
  - Returns: {"type": "image", "mimeType": "image/png", "base64Data": "<base64 string>"}

=== ACTIVE COMMAND QUERY ===

activeCommand:
  - Returns the currently open command dialog's id, name, tooltip, and all visible input values
  - No parameters required
  - Returns {"activeCommand": null} if no command dialog is active
  - isDefaultCommand: true when the active command is the session default (no interactive dialog)
  - Each input includes: name, type, and type-specific fields:
    - value/angle: {"name":"Radius","type":"value","value":1.25,"expression":"1.25 cm"}
    - checkbox:   {"name":"Tangent Chain","type":"checkbox","value":true}
    - dropdown:   {"name":"Coolant","type":"dropdown","value":"Flood","enum":["Disabled","Flood",...]}
    - selection:  {"name":"Edges","type":"selection","selectionCount":2,"selections":[{"entityType":"adsk::fusion::BRepEdge","selectionPoint":[x,y,z]},...]}
    - string:     {"name":"Spindle Speed","type":"string","value":"5000.00 rpm"}
    - table:      {"name":"Fillets","type":"table","rows":[[...inputs...],[...inputs...]]}
    - other:      {"name":"...","type":"<derived type>"} (buttons, custom inputs, etc.)
  - Use this query to read the current state of an active command

```

Input schema:

```json
{
 "properties": {
  "antiAliasing": {
   "description": "Enable anti-aliasing for 'screenshot' query (default: true).",
   "type": "boolean"
  },
  "apiCategory": {
   "description": "The category of objects to search for in the documentation for the 'apiDocumentation' query. Use 'class' to search class names, 'member' to search property, function, or enum value names, 'description' to search for class or member descriptions, or 'all' to search all of these.",
   "enum": [
    "class",
    "member",
    "description",
    "all"
   ],
   "type": "string"
  },
  "direction": {
   "description": "Camera direction for 'screenshot' query before capture. Use 'current' to keep current view, or a standard/view cube direction: 'front', 'back', 'bottom', 'top', 'left', 'right', 'iso-bottom-left', 'iso-bottom-right', 'iso-top-left', 'iso-top-right'.",
   "enum": [
    "current",
    "front",
    "back",
    "bottom",
    "top",
    "left",
    "right",
    "iso-bottom-left",
    "iso-bottom-right",
    "iso-top-left",
    "iso-top-right"
   ],
   "type": "string"
  },
  "filter": {
   "description": "A filter for the types to search for in the 'apiDocumentation' query. Use a '.' separated list of namespace and class names to optionally limit the search to a specific namespace or class.\nExample: 'adsk.cam' will limit the search to the cam namespace. 'adsk.fusion.Extrude' will limit the search to the Extrude class.",
   "type": "string"
  },
  "height": {
   "description": "Image height in pixels for 'screenshot' query (default: canvas height, range: 32-4096).",
   "maximum": 4096,
   "minimum": 32,
   "type": "number"
  },
  "name": {
   "description": "Document search term (fuzzy match on document name).",
   "type": "string"
  },
  "operation": {
   "description": "Document operation identifier.",
   "enum": [
    "search",
    "open",
    "recent"
   ],
   "type": "string"
  },
  "project": {
   "description": "Document search project name or id filter. Searches all projects if not specified.",
   "type": "string"
  },
  "queryType": {
   "description": "Type of geometry query to perform. Polymorphic queries adapt behavior based on entityToken type. List queries enumerate all entities. Parameter queries access design metadata.",
   "enum": [
    "apiDocumentation",
    "licensing",
    "screenshot",
    "document",
    "projects",
    "activeCommand"
   ],
   "type": "string"
  },
  "searchPattern": {
   "description": "Regular expression pattern. For 'apiDocumentation' query: searches API class/member names. For 'materialLibraries' query: filters material/appearance names by pattern.",
   "type": "string"
  },
  "transparentBackground": {
   "description": "Use transparent background for 'screenshot' query (default: true).",
   "type": "boolean"
  },
  "width": {
   "description": "Image width in pixels for 'screenshot' query (default: canvas width, range: 32-4096).",
   "maximum": 4096,
   "minimum": 32,
   "type": "number"
  }
 },
 "required": [
  "queryType"
 ],
 "type": "object"
}
```

## fusion_mcp_update

```text
Update the active Fusion model.

This tool provides undo and redo operations.

=== FEATURE TYPES ===

undo:
  Undoes the most recent operation in the active document
  Required parameters:
    - featureType: "undo"
  Returns: {"success": true, "message": "Undo completed successfully", "canUndo": true, "canRedo": true}
  Error cases:
    - Nothing to undo: {"success": false, "error": "Nothing to undo", "canUndo": false, "canRedo": false}
    - Interactive mode: {"success": false, "error": "Cannot undo during interactive operation..."}
  Notes:
    - Undoes the last committed transaction (e.g., create feature, delete, edit)
    - Cannot undo during preview or interactive commands (fails gracefully)
    - Response includes canUndo/canRedo status for UI feedback

redo:
  Redoes the most recently undone operation in the active document
  Required parameters:
    - featureType: "redo"
  Returns: {"success": true, "message": "Redo completed successfully", "canUndo": true, "canRedo": false}
  Error cases:
    - Nothing to redo: {"success": false, "error": "Nothing to redo", "canUndo": true, "canRedo": false}
    - Interactive mode: {"success": false, "error": "Cannot redo during interactive operation..."}
  Notes:
    - Redoes the last undone transaction
    - Cannot redo during preview or interactive commands (fails gracefully)
    - Response includes canUndo/canRedo status for UI feedback

=== EXAMPLES ===

Undo the last operation:
{
  "featureType": "undo"
}

Redo the last undone operation:
{
  "featureType": "redo"
}

```

Input schema:

```json
{
 "properties": {
  "featureType": {
   "description": "Type of update",
   "enum": [
    "undo",
    "redo"
   ],
   "type": "string"
  }
 },
 "required": [
  "featureType"
 ],
 "type": "object"
}
```

