# Design System Document: The Living Archive

## 1. Overview & Creative North Star
**Creative North Star: "Editorial Archeology"**

This design system is built to honor the legacy of Rafael Ortizgris Meixueiro not as a static museum piece, but as a living, breathing editorial experience. We reject the "template" look of standard tribute sites. Instead, we embrace **Editorial Archeology**: a style that feels like a high-end art publication layered over the physical textures of Mexican soil and stone.

The experience is defined by intentional asymmetry, high-contrast typographic scales, and the "layered" feel of an archive. We use modern digital techniques—glassmorphism and tonal layering—to translate pre-Hispanic architectural weight into a mobile-first, accessible interface.

---

## 2. Colors: Earth, Stone, and Sky
The palette is a sophisticated interpretation of traditional Mexican pigments, translated through Material Design logic to ensure accessibility and depth.

### The Palette
- **Primary (Terracotta):** `#973100` / `#C04000` — Used for brand expression and primary calls to action. It represents the clay and the earth.
- **Secondary (Turquoise):** `#006a62` — Used for interactive accents and secondary highlights, reflecting the sky and precious stones.
- **Tertiary (Ochre):** `#804400` — Used for refined details and historical emphasis.
- **Surface (Deep Green Tint):** `#e9ffec` — A soft, organic base that feels more "alive" than a clinical white or grey.

### The "No-Line" Rule
To maintain an editorial feel, **1px solid borders are prohibited for sectioning.** Boundaries between content must be defined solely through background color shifts. Use `surface_container_low` sitting on a `surface` background to create a "section." The eye should perceive change through tone, not lines.

### Surface Hierarchy & Nesting
Treat the UI as physical layers of fine paper or polished stone.
- **Base Layer:** `surface`
- **Navigation/Cards:** `surface_container_low`
- **Interactive Elements:** `surface_container_high`
By "nesting" these tiers, we create depth. A `surface_container_highest` card should only ever sit on a `surface_container_low` background, creating a soft, natural hierarchy.

### Signature Textures & Glass
- **The Glass Rule:** For floating navigation or modal overlays, use semi-transparent versions of `surface` or `secondary_container` with a `backdrop-filter: blur(20px)`. This keeps the "dramatic" feel while ensuring the background motifs bleed through.
- **Gradients:** Use subtle linear gradients (e.g., `primary` to `primary_container`) for large hero backgrounds to add "soul" and avoid the flatness of digital-only design.

---

## 3. Typography: The Curated Voice
We pair a stately, high-contrast serif with a utilitarian, modern sans-serif to create a dialogue between the past and the present.

- **Headlines (notoSerif):** This is our "Historical" voice. Used for `display` and `headline` tiers. It should feel authoritative and dramatic. Encourage the use of `display-lg` for hero sections, even on mobile, to create a bold, "poster-like" impact.
- **Body & Labels (manrope):** This is our "Modern" voice. Used for `body`, `title`, and `label` tiers. It provides extreme legibility at small sizes and balances the ornate nature of the Serif.

**Typographic Intent:** 
- Use `display-md` with `notoSerif` for quote blocks to create visual pauses in long-form content.
- Use `label-md` with `manrope` in all-caps with 0.1em tracking for "Gallery Tags" or metadata to mimic museum signage.

---

## 4. Elevation & Depth
In this design system, elevation is a matter of **light and tone**, not structural shadows.

- **Tonal Layering:** Avoid shadows for static cards. Instead, use the `surface-container` scale to "lift" elements.
- **Ambient Shadows:** For "floating" action buttons or active states, use a shadow with a 24px blur and only 6% opacity. The shadow color should be a tinted version of `on-surface` (`#002110`) to ensure it looks like a natural shadow cast on a green-tinted stone, rather than a grey smudge.
- **The "Ghost Border" Fallback:** If a divider is absolutely necessary for accessibility, use the `outline_variant` token at **15% opacity**. It should be felt rather than seen.
- **Pre-Hispanic Motifs:** Incorporate "Stepped Fret" patterns (Greca) as low-opacity (5%) SVG backgrounds within `surface_container_low` sections. They should appear as if they are etched into the background.

---

## 5. Components

### Buttons
- **Primary:** Filled with `primary`, text in `on_primary`. Use `rounded-lg` (0.5rem). No border.
- **Secondary:** Filled with `secondary_container`, text in `on_secondary_container`.
- **Tertiary:** Text-only in `primary` with a subtle `notoSerif` title style.

### Cards & Lists
- **The Editorial Card:** No borders. Use a `surface_container_low` background. Image should be top-aligned with no padding, bleed-to-edge. 
- **Spacing as Divider:** Forbid the use of divider lines in lists. Use `24px` of vertical white space from the spacing scale to separate items.

### Pre-Hispanic Separators
- A custom component unique to this system. Use a geometric "Stepped Fret" SVG pattern as a center-aligned horizontal separator. Use `outline_variant` at 30% opacity for the color.

### Input Fields
- Use a "Minimalist Archive" style: A background of `surface_container_highest` with only a bottom-border of 2px in `outline`. The label should use `label-md` in `primary` color when focused.

---

## 6. Do's and Don'ts

### Do:
- **Do embrace asymmetry.** Align text to the left while placing images with a slight right-hand offset to create a dynamic, editorial rhythm.
- **Do use "Breathable" padding.** On mobile, ensure at least 24px of horizontal padding to give the artist’s work room to exist.
- **Do use the Turquoise (`secondary`) sparingly.** It should be a "spark" of light against the earthy Terracotta and Greens.

### Don't:
- **Don't use pure black (#000000).** Use `on_background` (`#002110`) for all text to maintain the organic, deep-green tonal integrity.
- **Don't use "Standard" Material shadows.** Avoid the default "Elevation 4" or "Elevation 8" styles; they feel too "app-like" for a cultural tribute.
- **Don't crowd the imagery.** Rafael Ortizgris Meixueiro’s work is the hero. The UI is the frame. If in doubt, add more white space.
- **Don't use 100% opaque borders.** This breaks the illusion of natural, layered materials.