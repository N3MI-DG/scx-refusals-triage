# Bad solids SolidCraft builds without a warning

These are not refusals. Each fillet builds and shows no error, but two faces of the solid cross each other.

All three are the case lab's `concave_square_loft` (split sides, `sag` 4 mm) with its base outline rounded. The case lab calls the same three sizes invalid (`FacesCross`).

- The fillet's radius is the user parameter `bot`: 0.2, 0.4 and 0.8 mm are bad. `works/` has 0.6 mm, where the check finds no crossing.
- To see it, run `diagnostics.validation {"prove": true}` on the open design. `crossings` lists a point where two faces cross; the points are in index.csv.
- SolidCraft's check after each feature does not look for crossing faces, which is why nothing is reported.
- `../tools/gaps/cross.py` runs that check on saved designs.
