# Rocket Catcher — EECS C106A Fall 2026, Team 28

Project website for a UR7e arm that tracks, predicts and catches a swinging foam rocket with one wrist camera.

## View locally
Open `index.html` in a browser, or run `python3 -m http.server` in this folder and go to http://localhost:8000.

## Publish on GitHub Pages
Settings → Pages → Source: "Deploy from a branch" → `main`, folder `/ (root)`.

## Layout
- `*.html` — one file per page (Introduction, Design, Implementation, Results, Conclusion and Team, Appendix)
- `assets/css/site.css` — all styles
- `assets/video`, `assets/img`, `assets/fig` — media

## Review before submission

- Agree on each team member's contributions and fill in the team section.
- Attach or link the original simulation scripts, settings and trial results. The three published simulation summaries report different results for an 8 cm swing.
- Confirm that course staff can access the project repository and clarify whether any custom CAD should be included.
- If an actual wrist-camera or RViz frame is available, use it to illustrate perception alongside the pipeline diagram.

The independent estimator check is `analysis/check_estimator.py`. Run `python analysis/check_estimator.py /path/to/eecs106a-proj` using project commit `61b4670` and NumPy to reproduce the estimator-only results.
