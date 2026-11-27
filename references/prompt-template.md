# Prompt templates — shelf display

Write prompts in English. Quote confirmed Chinese text verbatim, e.g. `"2元3条"`.
One display type per image. Product facts (brand / packaging / price) come from the
user, never invented.

## hanging-strip (default — the photo the user sent)

```
Photorealistic supermarket shelf-end hanging-strip display, vertical photo.
A bright yellow PDQ header display box on top with the exact product branding,
rows of [PRODUCT, exact packaging colour and logo] hanging in vertical strips
from yellow plastic hooks, 3-4 strips side by side, each strip with 6-8 identical
small packs in a neat overlapping column.
Blue shelf-edge price tags below each strip reading "[PRICE / PROMO, verbatim]".
To the right, a normal supermarket shelf with shampoo bottles, slightly out of
focus. Bright fluorescent supermarket lighting, clean white tiled floor,
shot on a phone, slight wide-angle, no people, no extra text, no invented brands.
Keep the product packaging, logo and colours exactly as in the reference photo.
```

Example for the photo sent (珍饼 / 酸条, replace facts with the user's confirmed ones):

```
Photorealistic supermarket hanging-strip display, vertical photo.
Yellow PDQ header box on top printed with "珍饼 酸条" in red and yellow.
Three columns of small yellow snack packs hanging from yellow hooks, each pack
printed "珍饼 酸条", price tag "2元3条" on the header and "5.00" / "6.00" on blue
shelf-edge tags below. Right side: supermarket shelf with yellow and blue shampoo
bottles. Bright supermarket lighting, tiled floor, phone photo, no people.
```

## shelf

```
Photorealistic supermarket shelf row, eye-level, straight-on.
[NUMBER] identical [PRODUCT, exact packaging] lined up in a neat row on a
light-wood shelf, shelf-edge price tag reading "[PRICE]" under each facing,
clean background aisle, bright even lighting, no people, no extra text.
```

## pdq-box

```
Photorealistic PDQ counter display box on a supermarket shelf.
A [COLOUR] corrugated display box with header card reading "[BRAND / HEADLINE]",
filled with [PRODUCT] standing upright in two rows, price tag "[PRICE]" on the
shelf edge below, bright supermarket lighting, no people, no invented text.
```

## endcap / stack

```
Photorealistic supermarket endcap display, full-face.
[ PRODUCT ] stacked in a neat [NUMBER]-high pyramid on a pallet display,
header sign reading "[HEADLINE]", price sign "[PRICE]" at the base,
bright aisle lighting, tiled floor, no people, no extra text.
```

## Negative constraints (append when the model adds junk)

```
Do not add extra brands, extra flavours, extra price tags, people, hands,
blurred text, or a poster / collage look. Do not change the packaging, logo,
flavour, count, or price.
```
