# Two Clean Streams, One Corroding Tee

Wednesday 2027-01-06

![Two Clean Streams, One Corroding Tee](../media/188_two_clean_streams_one_tee.png)

Take two lines that each corrode at 0.05 mm/yr. The short run after the tee where they meet can corrode ten times faster.

One stream is a dry vapour with a trace of HCl. The other carries free water. Each has its own circuit and years of flat readings. Where they join, the acid finds the water, and for a short distance the wall sees what neither parent line ever does. API 571 (3rd Edition) describes this in reformer gas plants, in 3.37.4.

The numbers, for a 9.5 mm wall that needs 5.0 mm, if the mixing zone runs at 0.6 mm/yr:
- Parent circuits: 4.5 mm at 0.05 mm/yr is 90 years. The class ceiling applies, read every 10.
- Mixing zone: 4.5 mm at 0.6 mm/yr is 7.5 years. Half life 3.75.

If the tee sits inside a parent circuit, the plan reads it every 10 years, on CMLs that are somewhere else. The wall is at required thickness before the first visit.

The usual wrong move happens in the corrosion study, not in the field. Each stream is reviewed alone, both come out benign, and the place where the chemistry changes belongs to nobody.

API 570 (4th Edition) 5.9 words it as a task: "All potentially problematic (subject to corrosion or cracking) mixing points should be identified and reviewed". Those found susceptible may become separate circuits.

What I do:
- List every tee where the streams differ in temperature, phase or composition.
- For each, ask what the mixture has that neither parent has: liquid water, an acid, a salt, a temperature swing.
- Where the answer is "something", give it a circuit and scan it, with angle beam where cracking is credible.

On Monday, count the tees between different streams on one unit's P&IDs. Then count how many have a circuit.

Which mixing point has surprised you most?

## Requirements quoted

> "All potentially problematic (subject to corrosion or cracking) mixing points should be identified and reviewed"
>
> API 570, 5.9

## Note

References: API 570, 4th Edition (2016), 5.9 Mixing Point Inspection, and API 571, 3rd Edition (2020), 3.37 Hydrochloric Acid Corrosion. NACE SP0114 covers process mix points in depth. Rates and thicknesses are illustrative.
