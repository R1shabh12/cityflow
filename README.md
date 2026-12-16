# CityFlow

A Python simulation of a two-road intersection. It compares a fixed signal with a signal that chooses the longer queue every five steps. Both policies see exactly the same seeded arrivals, so the choice of signal is the only difference in each comparison.

## Run the simulation

Requires Python 3.8 or newer. No packages to install.

```sh
python main.py --steps 200 --seed 12 --north 0.7 --east 0.3
```

| Signal | Arrivals | Served | Still waiting | Mean queue (cars) |
| --- | ---: | ---: | ---: | ---: |
| Fixed | 194 | 147 | 47 | 24.86 |
| Adaptive | 194 | 186 | 8 | 5.17 |

This is one simulated run, not a general claim about traffic. Try a different seed or equal arrival probabilities to see how much the outcome changes.

## Model and limits

Each road can have at most one arrival per step, and the green road can serve one car per step, oldest first. Mean wait counts only cars that depart before the simulation ends, so read it alongside the final queue. The model has no amber phases, pedestrians, or coordination with other junctions.

## Tests

```sh
python -m unittest discover -s tests -v
```
