# Burstdeck examples

Small, honest jobs to try [Burstdeck](https://github.com/maxim91136/burstdeck) with: each one uses every core of the server it runs on, keeps one line of progress for the panel and writes its result as JSON.

## Start here (no setup needed)

1. Click **Use this template → Create a new repository** at the top of this page. Pick a name, keep it **Public**.
2. In your new repository, open `run.py` and change the part marked *YOUR WORK* (or keep it for a first test).
3. In your Burstdeck panel, open **Your jobs → New job**, paste the link to your repository and save. The panel finds `run.py` by itself.
4. Get the price, approve, and download `results/` when the run is done.

## More examples

| Folder | What it does | Install | Command | Open in your panel |
|---|---|---|---|---|
| `pi/` | Estimates π with random points | nothing | `python3 run.py` | [![Run with Burstdeck](https://burstdeck.dev/badge.svg)](https://burstdeck.dev/#job?repo=https%3A%2F%2Fgithub.com%2Fmaxim91136%2Fburstdeck-examples&name=Estimate+%CF%80&run=python3+run.py&dir=pi&progress=progress.txt&cores=8&hours=1) |
| `primes/` | Counts the primes below 2 billion (known answer: 98,222,287) | nothing | `python3 run.py` | [![Run with Burstdeck](https://burstdeck.dev/badge.svg)](https://burstdeck.dev/#job?repo=https%3A%2F%2Fgithub.com%2Fmaxim91136%2Fburstdeck-examples&name=Count+primes&run=python3+run.py&dir=primes&progress=progress.txt&cores=32&hours=1) |
| `matrix/` | Measures matrix multiplication speed with NumPy | `pip3 install -r requirements.txt` | `python3 run.py` | [![Run with Burstdeck](https://burstdeck.dev/badge.svg)](https://burstdeck.dev/#job?repo=https%3A%2F%2Fgithub.com%2Fmaxim91136%2Fburstdeck-examples&name=NumPy+speed+test&run=python3+run.py&setup=apt-get+install+-y+-q+python3-pip+%26%26+pip3+install+--break-system-packages+-r+requirements.txt&dir=matrix&progress=progress.txt&cores=8&hours=1) |

## Use one in your panel

The buttons above fill in the form in your own panel. They start nothing: you still check the code, see the price and approve.

Or open **Your jobs → New job** in your panel and pick one of the templates. Or paste this repository's link, set the folder (for example `pi`) under *More settings*, and the command `python3 run.py`.

Every example writes into `results/` and `progress.txt` inside its folder. The panel's default result setting (*everything your script creates or changes*) picks both up.

## Try them at home first

Every example also runs on a normal computer. A small size takes a few seconds and shows the same files:

```
PIECE=100000 python3 run.py
cd pi && POINTS=1000000 python3 run.py
cd primes && LIMIT=10000000 python3 run.py
cd matrix && SIZE=500 python3 run.py
```

Run each line from the top folder. `python3 -m unittest discover -s tests` does this for all of them and compares the results with known answers (`matrix` only where NumPy is installed).

## Make your own

Any public Git repository works the same way:

1. Put your script in the repository and commit it.
2. Make it use all cores if it can (`os.cpu_count()` in Python, `$(nproc)` in a shell).
3. Write what you want to keep into files. Everything new or changed is saved as the result.
4. Optional: write one line of progress into a file and name it in the job.

The panel runs exactly the commit you see before you approve, so later pushes never change a run you approved.

## License

MIT, see `LICENSE`.
