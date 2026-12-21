# Free-Fall Motion: Physics Simulation

A Python project for studying vertical free fall near Earth's surface. It calculates an object's motion under constant gravitational acceleration and plots height, velocity and acceleration against time. Suitable for an introductory university mechanics project at USTHB.

## Physical situation

A small ball is released from rest from a height of **15.0 m** above level ground. Neglect air resistance and take gravitational acceleration as **g = 9.81 m/s²**.

### Questions
1. Identify the system and forces acting on it.
2. Choose a vertical axis and state your sign convention.
3. Write acceleration, velocity and height as functions of time.
4. Calculate the time taken to reach the ground.
5. Calculate velocity and speed immediately before impact.
6. Describe the height-time, velocity-time and acceleration-time graphs.
7. Explain how air resistance would change the model.

## Theory

Take upward as positive and the ground as h = 0. With no air resistance, the only force is weight:

`ΣF_y = -mg`, therefore `a_y = -g`.

For initial height h₀ and initial velocity v₀:

- `a(t) = -g`
- `v(t) = v₀ - gt`
- `h(t) = h₀ + v₀t - ½gt²`

For h₀ = 15.0 m and v₀ = 0, impact occurs when h(t) = 0:

`t_f = sqrt(2h₀/g) = sqrt(30/9.81) ≈ 1.75 s`

Impact velocity: `v(t_f) = -gt_f ≈ -17.2 m/s`. The negative sign means downward; impact speed is approximately 17.2 m/s.

## Project files

- `free_fall.py` — simulation, calculations and plots.
- `test_free_fall.py` — automated unit tests.
- `requirements.txt` — Python dependencies.
- `.gitignore` — files Git should ignore.

## Installation

Requires Python 3.9 or newer.

```bash
git clone https://github.com/khaledbounah/free-fall-physics-project.git
cd free-fall-physics-project
python -m venv .venv
```

Activate the environment:

**Windows:** `.venv\Scripts\activate`

**Linux/macOS:** `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

Default case (15 m, released from rest):

```bash
python free_fall.py
```

Try a 20 m drop:

```bash
python free_fall.py --height 20
```

Try an object launched upward from 10 m at 5 m/s:

```bash
python free_fall.py --height 10 --velocity 5
```

Choose a graph filename:

```bash
python free_fall.py --height 15 --output my_graph.png
```

The program prints the impact time and velocity, displays height/velocity/acceleration plots, and saves a PNG graph. **Sign convention:** upward is positive, so downward velocity is negative.

## Tests

```bash
python -m unittest -v
```

## Assumptions and limitations

- One-dimensional vertical motion.
- Constant gravitational acceleration.
- Air resistance and wind are neglected.
- The object is treated as a point mass.
- Level ground is defined as zero height.

With air resistance, acceleration is generally not constant and these equations do not fully describe the motion.

## Possible extensions

- Compare different initial heights and velocities.
- Compare Earth's gravity with the Moon's.
- Add air resistance and compare with the ideal model.
- Animate the falling object.

## Author

- **Name:** Khaled Bounah (edit if needed)
- **University:** University of Science and Technology Houari Boumediene (USTHB)
- **Course:** Mechanics / Physics
- **Academic year:** 2026–2027

## License

MIT. If you intend to distribute this project under the MIT License, add a standard MIT `LICENSE` file.
