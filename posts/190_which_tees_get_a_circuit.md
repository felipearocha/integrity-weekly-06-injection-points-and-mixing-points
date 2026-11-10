# 37 Tees on the P&IDs. Which Ones Get Their Own Circuit?

Friday 2027-01-08

![37 Tees on the P&IDs. Which Ones Get Their Own Circuit?](../media/190_which_tees_get_a_circuit.png)

One unit's P&IDs show 37 tees where a stream joins another. Treat all as special and the program drowns. Treat none and you miss the two that leak.

Here is the triage I use, on three illustrative tees.

Tee 1: a DN 50 wash water line into a DN 250 overhead line. A small flow of water into a large process stream, which is the API 570 (4th Edition) definition of an injection point in 3.1.40. Own circuit, quill details on file, thickness readings every 3 years or less, by scan or grid.

Tee 2: an exchanger bypass rejoining the main line, 310 C meeting 140 C, with a control valve moving the split all day. Two process streams, so it is not an injection point. It is a mixing point with a 170 C difference, and as the split moves the wall at the tee can swing by up to that much. API 571 puts the rule of thumb for suspecting thermal fatigue at swings above about 110 to 165 C. The question here is cracking. Own circuit, crack detection at the tee. No thickness interval will help.

Tee 3: the discharges of two pumps in the same service at the same temperature. Nothing new is created where they meet. It stays in its circuit.

The wrong move runs both ways. One is giving tee 3 the full injection point treatment because a procedure says "all tees". The other is leaving tee 2 in a 10 year thinning circuit because nobody injects anything there.

API 570 5.9 expects the sorting: "some mixing points may not require any special emphasis inspection techniques or intervals". The review is what the code asks for. The special inspection is not automatic.

On Monday, take one P&ID and run every tee through the three questions on the image. Write down the answers, including the ones that came out "ordinary".

How many mixing points does your program list separately from injection points?

## Requirements quoted

> "some mixing points may not require any special emphasis inspection techniques or intervals"
>
> API 570, 5.9

## Note

API 570, 4th Edition (2016): injection point defined in 3.1.40, mixing points in 5.9, injection point inspection in 5.10. The thermal fatigue rule of thumb is in API 571, 3rd Edition, 3.64.3. The flow is my practice, not a code flowchart.
