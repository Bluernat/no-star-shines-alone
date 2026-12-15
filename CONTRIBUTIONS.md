# Contributions

Bernat Cots, Davide Lauro and Ian Fontana Rava. The work was shared: each of us
simulated, each of us worked on the theory, and we wrote the report together. The
history is in the commits of the original repository, github.com/davidelauro/SIRS-on-STARS.

## How the project went

| When | What |
|---|---|
| early Oct | Read `project-sheet.pdf` and the papers it cites; set up the repository (Davide). |
| Oct 15 | First SIS and SIRS simulators and the star generator, written by us (Bernat); the AI-written simulators of that day were removed (Davide). |
| Nov 11–16 | Warm-up, Parts 1–2 of the sheet: SIS and SIRS on a star. Davide ran the SIRS experiments (rounds, root immunity, η), Ian the SIS experiments (exponential time, large λ). |
| Nov 13–22 | Heuristics for the star: Davide derived the exponent of eq. (3) (rounds); Ian worked on the SIS heuristic. |
| Nov 14 | Configuration-model generator and fast SIRS simulator (Bernat). |
| Nov 19–25 | Part 3(b) work plan, items 1–10: λ scans, network vs star, survival vs d_max, hub removal, infection by degree, thresholds against n (Ian); simulation protocol and time cap (Bernat). |
| Nov 26 | Hub and random cuts on the degree-penalised network (Davide). |
| Dec 1–5 | Theory drafts for Part 3(b): the core and its growth step, items 11–15 (Ian); SIS vs SIRS localisation (Ian); interventions and the penalty threshold (Bernat). |
| Dec 5–15 | Report; final Experiments 3–4 on Kaggle (Bernat); this repository. |

## Who did what

| | Bernat | Davide | Ian |
|---|---|---|---|
| Simulators | SIS/SIRS simulators, star and configuration-model generators, fast network simulator | faster SIRS star simulator (with AI, from our code) | SIS version of it (with AI) |
| Warm-up (stars) | exponential-time check | SIRS experiments, notebook for the group | SIS experiments |
| Heuristics and theory | checked the heuristics for the report | eq. (3), the SIRS rounds exponent | SIS heuristic; theory drafts on the core |
| Network experiments | λ₅₀, Experiments 3 and 4 | penalised network with cuts | Experiments 1 and 2 (network vs star, localisation) |
| Report | assembled and edited the report | introduction | localisation section |

The abstract was written by the group. See `AI/AI_USE_SUMMARY.md` for how we used AI.
