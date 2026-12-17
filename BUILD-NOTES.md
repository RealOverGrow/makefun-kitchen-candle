# Build notes

Gate (verbatim from rules): "/output/entry.txt is UTF-8 text of 1 to 1000
characters, not only white space." Re-verified live 2026-12-17 via curl
(text-only): entry_fee null / entryFeeUsd null, deadline
2026-12-17T12:00:00Z (19:00 WIB). Entry fills the gate near cap.

Density choices (recipe lessons): percentages + 0.01g quantities that sum
exactly (5.44+4.48+3.52+2.56=16.00g; 184.00+16.00=200.00g; 8.70% load on
wax), melt/add/pour temps with the chemistry reason (hotter strips lavender
top notes, cooler leaves oil unbound), cure 7d/14d, day-7 tuning both ways
(lavender soapy → 12%; weak throw → 9.50% load), safety chemistry correct
(flammable fragrance oil, IFRA candle maximum, water-bath only, wick trim,
4h limit, 10mm stop).

Draft alternatives considered:
A) Paraffin 4627, 10% load, double wick — stronger throw, but hotter pour,
   soot risk, less beginner-friendly in a kitchen; rejected.
B) Pure soy 464, 6% load — gentler, but weak hot throw for dark woods and
   frosting; rejected for soy-coconut at 8.70%.
C) Lavender-led 25% "frosted" opening — drifts from the mahogany/teakwood
   core the judge weighs first; kept lavender at 16% as the frosted lift.
D) Essential-oil-only blend — poor hot throw, IFRA limits bite harder,
   cost per candle high; fragrance oils are the weighable beginner route.

Chosen draft fills ~996/1000 chars. Delivery: main.py writes only
$OUTPUT_DIR/entry.txt (default /output), gate-asserted; print is not delivery.
