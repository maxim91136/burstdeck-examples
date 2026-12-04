# Burstdeck examples

Small, honest jobs to try [Burstdeck](https://github.com/maxim91136/burstdeck) with: each one uses every core of the server it runs on, keeps one line of progress for the panel and writes its result as JSON.

## Start here (no setup needed)

1. Click **Use this template → Create a new repository** at the top of this page. Pick a name, keep it **Public**.
2. In your new repository, open `run.py` and change the part marked *YOUR WORK* (or keep it for a first test).
3. In your Burstdeck panel, open **Recipes → Add your own script**, paste the link to your repository and save. The panel finds `run.py` by itself.
4. Get the price, approve, and download `results/` when the run is done.

## More examples

| Folder | What it does | Install | Command |
|---|---|---|---|
| `pi/` | Estimates π with random points | nothing | `python3 run.py` |
| `primes/` | Counts the primes below 2 billion (known answer: 98,222,287) | nothing | `python3 run.py` |
| `matrix/` | Measures matrix multiplication speed with NumPy | `pip3 install -r requirements.txt` | `python3 run.py` |

## Use one in your panel

In your Burstdeck panel, open **Recipes → Add your own script** and pick one of the templates. Or paste this repository's link, set the folder (for example `pi`) under *More settings*, and the command `python3 run.py`.

Every example writes into `results/` and `progress.txt` inside its folder. The panel's default result setting (*everything your script creates or changes*) picks both up.

## Make your own

Any public Git repository works the same way:

1. Put your script in the repository and commit it.
2. Make it use all cores if it can (`os.cpu_count()` in Python, `$(nproc)` in a shell).
3. Write what you want to keep into files. Everything new or changed is saved as the result.
4. Optional: write one line of progress into a file and name it in the recipe.

The panel runs exactly the commit you see before you approve, so later pushes never change a run you approved.

## License

MIT, see `LICENSE`.
