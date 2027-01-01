# UI that fits its product

For building, changing or reviewing a graphical interface. What the owner or brand chose and the existing design system win over every line here. Then accessibility and working behaviour, then clarity, then style. Inside an existing product match its tokens and components; do not restyle what the task does not touch.

## 1. Decide before code

Write down: what the product is, who uses it, the one job of this screen. Then 4–6 colors with a role each, one or two typefaces, the layout in a sentence and one memorable element, all taken from the product's own world.

Default test: would the same plan suit a different product? Change the part that would. Avoiding purple is not enough, because the usual escapes are defaults too: cream with serif and terracotta, near-black with one acid accent, emerald, navy or slate, one flat vivid hero. So is the first image the subject suggests (night → navy and amber): look for a second idea.

## 2. Defaults that need a reason

One of these proves nothing. Several together with no reason make a template.

- Color: purple or blue gradients, gradient text, glows and blurred orbs, glass on resting surfaces, a dark theme nobody asked for.
- Layout: hero → three icon cards → numbers → pricing → FAQ, equal cards for unequal content, cards in cards, a colored stripe on a card, grid-line backgrounds, decorative 01/02/03.
- Labels: a pill or small caps line above headings, status chips and pulsing dots with no live state, sparkle icons, emoji as icons, arrows on every button.
- Type: a typeface nobody chose, one accented word in the headline, monospace for things that are not code or data.
- Motion: the same fade on every section, marquees, count-up numbers, lifting cards that are not clickable, scroll hijacking.
- Words: "seamless", "elevate", "supercharge", "not X, but Y", slogans of three, "Get started" without an object, "Something went wrong".

Never, whatever the style: invented reviews, customers, numbers or ratings; fake timers or scarcity; a refusal harder than acceptance; costs shown late. Missing proof means no proof section. Reread every sentence, headline included: it promises nothing the facts do not ("at your door" for a pickup-only shop). Sample data is labelled as sample on the screen.

## 3. Make it good

- One primary action per screen. Three levels of emphasis, made with weight and color as well as size.
- Group with space before boxes. Scale 4 8 12 16 24 32 48 64 96; the gap between groups at least twice the gap inside. A box only when it is the thing acted on.
- Text scale such as 12 14 16 20 24 32 48, body 16 px, nothing under 12 px even in charts on mobile, lines near 70 characters, left aligned. Larger text takes tighter spacing.
- Neutrals tinted from the product color, all warm or all cool. Accent on what can be clicked.
- Lists start with what needs attention first, the nearest deadline on top. Each value appears once.
- One way to show depth. In dark themes raise surfaces by lightness, not shadow.
- Outer radius = inner radius + gap. One icon family and stroke. Button side padding twice the vertical.
- Real content, and the product itself visible early. No photo or screenshot available: ask for one and say what is missing. Never fill the gap with a fake. Each number has a comparison, target or trend. Charts answer a question; bars start at zero; scales and units are labelled.
- Buttons say verb and object and keep that name through the flow ("Publish" → "Published"). Errors say what happened and what to do.
- Motion under 300 ms, interruptible, starting from what opened it, with a reduced-motion version. Nothing stays hidden if the animation never runs.

## 4. Behaviour people expect

- Filters, tabs and pages live in the URL. Back restores position. Links are real links.
- Labels stay visible, paste is never blocked, input survives errors, focus goes to the first error, unsaved changes warn.
- Loading, empty, no results, error, success and disabled states exist. Skeletons match the content.
- Very long text, zero and many records, narrow and very wide screens hold. No horizontal page scroll.
- Inputs at least 16 px on touch, targets 44 px where possible. Nothing essential on hover only.
- No leftovers: starter favicon or title, sample names, dead links, builder badges.

## 5. Check the render

Look at screenshots at the configured viewports, in each theme. Then:

1. Blur it. The primary action and the main content still stand out.
2. Hide the logo. It could not belong to a competitor.
3. Remove a border, shadow or background. If nothing is lost, leave it out.
4. Confirm the chosen typeface really loads. A name in the CSS without a file or a system font falls back silently.
5. Keyboard only, 200% zoom, reduced motion, console open.

Fix, then remove one decoration that does no work. If the design is already intentional, stop: do not invent problems. Passing this list means the clichés are gone, not that the design is good.
