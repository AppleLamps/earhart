# Where is Amelia Earhart's plane?

**Our answer: on the seabed near Howland Island, and the best place to look is a strip of ocean 16 to 30
nautical miles east and north-east of it that no published sonar search has ever covered.**

She made it to the Howland area on the morning of 2 July 1937. She never saw the island. She flew up and
down her navigation line until the fuel ran out, and the plane went into about 5,000 metres of water.

It was not Gardner Island (Nikumaroro). We took the main pillars of the castaway theory and tested each one
against physical data. They did not hold.

And here is the part that surprised us. Every published sonar search has gone west. 97% of the seabed
they covered lies west of Howland. All of it came up empty. No broadly published search has touched the east side.

![The seven most likely squares](analysis/out/top7.png)

*The seven squares we would search first. Grey is seabed already covered by sonar. Purple is how likely each
spot is after counting the searches that found nothing.*

We have not found the plane. Finding it takes a ship and a sonar. What
this repository gives you is the strongest case we could build from public data for where to send that
ship, the reasons the popular alternative fails, and every script you need to check us.

## The short version

- **Where:** in the sea within about 90 nm of Howland. On our map, 79% of what the searches have left
  lies inside that circle.
- **Why not found yet:** four sonar expeditions covered about 3,600 sq nm between 2002 and 2017. Together
  they only ever had a 31% chance of finding her. Seven times in ten, a plane that went down near Howland
  would still be waiting.
- **Where to look next:** seven 10 by 10 nm squares, five of them in one strip on the east side of Howland
  and two just south, by Baker Island. Coordinates are below.
- **How sure are we:** she went into the sea, about 90%. Within about 90 nm of Howland, about 70%. Further
  down her line to the south-south-east, 15% to 20%. Gardner Island or other land, about 10%. Those four
  figures are our judgement from the evidence. Everything else on this page is a number a script produces.

## The seven squares

Each square is 10 by 10 nautical miles, lined up with her 157/337 navigation line. They are ranked by how
well they hold up across 42 different sets of assumptions, not by one favourite model.

| Rank | Centre | From Howland |
|---|---|---|
| 1 | 1.135 N, 176.484 W | 21 nm north-north-east |
| 2 | 0.172 N, 176.619 W | 38 nm south |
| 3 | 0.019 N, 176.554 W | 47 nm south |
| 4 | 0.981 N, 176.419 W | 16 nm north-east |
| 5 | 0.828 N, 176.354 W | 16 nm east |
| 6 | 0.674 N, 176.289 W | 21 nm east-south-east |
| 7 | 1.288 N, 176.549 W | 29 nm north |

The full ranked list of 40 squares is in [`analysis/out/plan_all.csv`](analysis/out/plan_all.csv).

What the odds look like, if she went down near Howland:

- The seven squares together (700 sq nm) hold about 7.5% of what remains. Depending on the assumptions it
  is 6% to 19%.
- The first 40 squares (4,000 sq nm) hold about a third. That is about the same odds the searches of 2002
  to 2017 had with everything they covered.

Those numbers look small because the ocean is big. No single square is a likely find. This is a search
order, and it is the order that wastes the least sonar time.

## They looked west. The answer is probably east.

- Before anybody searched, about 31% of the chance lay east of Howland and 69% west. So going west first
  was reasonable. A plane west of the island that morning is looking into the low sun, which is a good
  reason for missing it.
- But the west has now been searched, hard. 3,628 sq nm of sonar, 97% of it west of the island. Nothing.
- Every empty square mile in the west moves the odds east. Today 44% of what remains lies east of Howland,
  and the densest part of it is a narrow strip that starts 16 nm from the island.
- The chart the searchers themselves published has a frame drawn on it, 112 by 48 nm. 76% of what remains
  lies outside that frame.
- The published chart also draws its sonar coverage 7% too large against its own islands. Placed
  correctly, 592 sq nm that were counted as searched were not.

One caveat on "never touched". Deep Sea Vision surveyed 5,400 sq nm in 2023 and 2024 and has not published
where. Satellite images show a vessel on 14 and 19 November 2023 at about 0.6 N, 176.2 W, right beside our
eastern strip. If that was their ship, part of the strip may have been looked at. Their track lines would
settle it.

## What we did

- **Flew more than 100 million simulated flights.** Each run takes 240,000 aircraft from their arrival
  near Howland to the end of their fuel. Every flight is then weighed against the record: the radio
  strengths the Itasca logged, the fact that nobody saw the island or the plane, the silence after the
  last call, and how long the fuel could last.
- **Rebuilt the weather of 2 July 1937** from the 20th Century Reanalysis and 483 ship weather reports, to
  get the winds she actually flew through.
- **Read 2,655 satellite passes** (about 40 GB of imagery over 304 days) looking for search vessels near
  Howland. Out of 25,512 objects, 4 were real vessels, all in the 2023 and 2024 search seasons.
- **Measured the Gardner reef from space.** 304 satellite passes, matched to the tide, give the height of
  the reef where the plane is supposed to have landed.
- **Re-read 12 GB of raw sonar records** from the 2009 expedition. Several hundred candidate targets came
  down to 19 that the raw records confirm as real objects, and one aircraft-sized contact that stands out:
  11 m long and 3 m high at 0.2411 N, 176.6678 W. It sits among rock outcrops and is most likely rock. The
  expedition did not go back to it.
- **Read the radio traffic.** 244 official messages and the 57 distress receptions that the castaway
  theory rates as credible.
- **Re-ran the bone study** against a public file of 1,415 skeletons.
- **Stress-tested the map** against 42 sets of assumptions and 10 different readings of the radio evidence.

About 150 scripts in all. Nothing here needs a login or private data.

## What we disputed: the case for Gardner Island

The castaway theory says she landed on a dry reef at Gardner Island, radioed for help for days, and died
there. We tested each pillar.

| The claim | What the data says | Sections |
|---|---|---|
| She landed on the reef at low tide | Low water that day was at 1750 GMT, before her last message at 2013. From about 2110 GMT no 300 m stretch of reef anywhere on the atoll was bare. Across 36 combinations of reef height, tide timing and sea level, no arrival the fuel allows finds a usable reef. | 1, 2, 5 to 7, 13 |
| The bones found in 1940 were hers | The 2018 study gave odds of 84 to 154 in favour. It treated her estimated bone lengths as exact. Put in the uncertainty and the odds fall to about 1 to 20. The bones fit an average European man. | 44 |
| Radio bearings pointed at Gardner | The same direction finder was aimed at the cutter Itasca, whose position is known. It was 19 and 36 degrees wrong, which is 580 and 860 nm off target. It could not tell Gardner from the Itasca. | 29, 43 |
| The "281 north" message came from Gardner | By its proponents' own figure it had a 0.6% chance of being heard from there. In that same hour the Itasca first keyed a call containing the words KHAQQ, HOWLAND and NORTH, and asked whether the aircraft was north or south of Howland. The message says north; Gardner is south. | 15, 48, 51 |
| Listeners heard her describe her situation | Of 47 credible receptions by professionals (ships, Navy, Coast Guard, Pan American), one says where she was or what state she was in. Of 10 by home listeners, six do, from 3,900 to 6,300 nm away. The one that names a reef came a day after "coral reef" was in the newspapers. | 49, 50 |
| She flew on to Gardner after her last call | She said she was switching to 6210 kHz. An aircraft heading for Gardner and calling on schedule would have been heard by the Itasca. The chance of three silent hours is 0.7%. | 57 |
| She had the fuel | She reaches Gardner in 29% to 49% of simulated flights. This one does not count against Gardner: the flight was feasible. | flight-model |

In fairness, two things still point Gardner's way. The number 281 matches Gardner's distance from the
equator, which happens by chance 2% to 8% of the time. And the reef there is the only surface near the
south end of her line that ever dries. That is why we say 10% and not zero.

## What else we found

- **The strength of her radio tells you she was close.** The Itasca logged her signal growing to full
  strength while the sun climbed. A signal bounced off the sky would have faded by 3 to 39 dB over that
  time. Hers behaved like a ground wave, and a ground wave means near. (Section 54)
- **The silence tells you she was down early.** After the last call the Itasca listened on both
  frequencies and logged nothing. In the model, 68% of aircraft are down by 2115 GMT. (Section 56)
- **A second candidate for the ship she saw.** At 1030 GMT she reported a ship in sight. It is usually
  taken to be USS Ontario. A British steamer's logbook puts that steamer 60 nm from Nauru at that minute,
  and shipping notices identify it as very probably the Myrtlebank. Which of the two she saw is still open,
  and it changes the fuel picture. (flight-model)
- **A one-way run north from the start is out.** If she turned north the moment she reached her line and
  never turned back, only about 1 flight in 100 fits the record. A turn north late in the search is a
  different matter: taken at 2000 GMT, it fits nearly as well as a turn south. (Sections 81, 84, 85)

## What could prove us wrong

- **She ran one way south and never turned back.** Then she is 75 to 210 nm south-south-east of Howland,
  on seabed nobody has searched. With her radio heard at full strength out to 87 nm, the record counts
  about 3 to 1 against it. A radio range under 60 nm rules out this early run. It does not rule out a
  straight leg begun after her last call, which the radio evidence cannot reach. We give it 15% to 20%,
  which is a judgement. (Sections 84, 85)
- **The navigator did not allow for the wind on the line.** Then she drifted west, and half of what
  remains lies 40 to 75 nm west of Howland, beyond all the charted sonar. Her own position report earlier
  in the flight gave a wind, so we think he was tracking it. (Section 81)
- **Somebody already searched the squares and did not say.** See the Deep Sea Vision caveat above. A
  1999 survey north-west of Howland is also on no chart.
- **The model is a model.** The probabilities are only as good as the flight, radio and fuel assumptions
  behind them. That is why the squares are ranked by what survives 42 versions of those assumptions.

## What would settle it

1. **Sonar on the seven squares.** 700 sq nm is a few weeks of work for a deep-tow or autonomous system.
2. **One number from Nauticos.** They have measured how far her radio could be heard at full strength
   using replica equipment, and have not published the distance. Under 60 nm removes the one-way case and
   makes the eastern strip the clear first choice. (Section 76)
3. **Track lines from Deep Sea Vision** for November 2023.
4. **One camera dive** on the 2009 contact at 0.2411 N, 176.6678 W. Rock is expected, but it is the only
   aircraft-sized return in the public records and it was never revisited.

## Reproduce it

Everything runs on public data with Python 3.

```
git clone https://github.com/byrohan/earhart
cd earhart/analysis
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

**Minutes, no big downloads.** These run from the files already in `analysis/out/`:

| Script | What it gives you | Section |
|---|---|---|
| `python3 where_final.py outline` | Sonar coverage placed correctly, and the 31% chance the searches had | 75 |
| `python3 plan.py` | A search order that holds under ten readings of the radio evidence | 79 |
| `python3 plan_all.py` | The 40 ranked squares across 42 sets of assumptions | 80 |
| `python3 top7.py` | The map at the top of this page | |
| `python3 where_1999.py` | How much an unpublished 1999 survey could matter | 77 |
| `python3 frame.py` | The frame on the searchers' own chart, and what lies outside it | 78 |
| `python3 voi.py` | Which unknown is worth most to settle | 83 |

**Longer, still no big downloads.** These fly the flights again, ten to forty minutes each:

| Script | What it gives you | Section |
|---|---|---|
| `python3 evidence.py && python3 flank.py` | The one-way and wind-drift cases against the record | 81 |
| `python3 oneway.py` | Where a one-way run south would end, under each radio reading | 84 |
| `python3 late_turn.py` | A late turn, or a heading held after the last call, against the record | 85 |

`plan.py`, `plan_all.py` and `voi.py` keep their simulated maps in `out/*_maps.npz`. Delete those files
first if you want every flight flown again from scratch.

**Everything.** `./run_all.sh` in `analysis/` and in `flight-model/` reruns the lot in order. The heavy
parts, and what they cost:

| Part | Download | Time |
|---|---|---|
| Weather, tides, reef, radio, bones (sections 1 to 58) | small files | about 12 minutes |
| 2009 sonar grids and images (59 to 63) | 9 GB | some hours |
| 2009 raw sonar records (64 to 70) | about 50 GB, fetched and deleted in turn | several hours |
| Satellite ship census (73) | about 40 GB read over HTTP, 100 MB kept | two to four hours |
| Flight, wind and fuel model (`flight-model/`) | about 60 MB | 15 to 25 minutes |

A handful of scripts in `analysis/` read the flight and fuel draws from `flight-model/`, so run that
folder's `fetch_20cr.py` and `winds.py` first if you want those.

## What is in here

```
README.md         this page
analysis/         104 scripts, their outputs in out/, and the full notebook
  README.md       84 numbered sections: every test, its numbers and its limits
  out/            results as JSON and CSV, maps as PNG
  run_all.sh      everything, in order
flight-model/     the flight from Lae: winds, ship reports, sun line, fuel
  README.md       the numbered items behind the wind, ship and fuel results
  out/
  run_all.sh
```

The section numbers in the tables above point into [`analysis/README.md`](analysis/README.md). That file
is long and dry on purpose. Every claim on this page has its working there, including the ones that went
against us.

## Data we used

All public. None of it was made for the Earhart case, which is the point.

- NOAA-CIRES-DOE 20th Century Reanalysis v3 (winds) and ICOADS 3.1 (ship weather reports)
- University of Hawaii Sea Level Center tide gauges and the GOT4.10c tide model
- Copernicus Sentinel-2 imagery through AWS Open Data, plus Landsat and VIIRS
- The 2009 Waitt Institute sonar survey from the Marine Geoscience Data System
  (doi:10.1594/IEDA/314653, doi:10.1594/IEDA/314108, data sets 14326 and 14327), licence CC BY-NC-SA 3.0 US.
  Not redistributed here. Figures and tables derived from it carry the same licence.
- Nauticos's published search chart
- The Itasca's radio logs, the Navy search reports and the post-loss radio signal catalog, as published in
  TIGHAR's document archive and Randall Jacobson's database. We disagree with TIGHAR's conclusion. We could
  not have tested it without the records they put online.
- The Goldman Osteometric Data Set, for the bone study
- US newspapers of July 1937 from the Library of Congress
- IGRF magnetic field model, ETOPO 2022 bathymetry, the NTIA ground-wave model, JPL ephemerides

Full citations with links are at the end of [`analysis/README.md`](analysis/README.md).

## Credit

This work grew out of an open research challenge on the Earhart disappearance, where independent
participants posted results and checked each other's. Some of what is here was found or confirmed by
them: the 7% scale error on the published chart, the pointer to the public 2009 sonar archive, and repeat
runs of several maps. They are credited by name where it happens in the notebook.

## The fine print

Nothing in this repository identifies the aircraft. That takes a photograph of wreckage or a serial
number. What is here is a set of measurements, a map built from them, and a search order. If you find a
mistake, open an issue. If you have a ship, start with square 1.
