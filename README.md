# NeuroCeiling-Sim v2.1.0

Complete archival backup of the Python simulator, 214-region atlas assets, static browser viewer, propofol and Alzheimer modules, tests, documentation and stimulant virtual-cohort experiment outputs.

The original software files are preserved without changes. This repository stores the complete directory as a ZIP archive divided into 20 MiB parts to support browser uploads. The source tree becomes available after restoration.

## Restore

Download this repository using **Code → Download ZIP** and extract it, or clone it. Keep all archive parts together with `restore.py` and `BACKUP_SHA256.json`, then run with Python 3.10 or newer:

```sh
python restore.py
```

The command validates every part, reconstructs the archive and restores the `NeuroCeiling-Sim/` directory. Every restored file is checked against its SHA-256 checksum. No external Python packages are required to restore the backup.

To use a different destination:

```sh
python restore.py --output /path/to/new/directory
```

## Run the simulator

Follow `NeuroCeiling-Sim/README.md` for dependencies and execution. For the Python studio:

```sh
cd NeuroCeiling-Sim
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python launch.py --studio
```

On Windows, activate the virtual environment with `.venv\Scripts\activate` instead. For the static viewer, no Python simulation backend is required:

```sh
python -m http.server 8080 --directory NeuroCeiling-Sim/web
```

Then open http://localhost:8080 in a browser.

## Provenance and verification

The original versioned `MANIFEST_SHA256.json` was checked against the source files before packaging. `BACKUP_SHA256.json` records every file in this complete backup, including experiment outputs added after the software release. The restored files are byte-identical to the local originals. This archival operation does not rerun or change the scientific verification suites.

Software DOI: https://doi.org/10.5281/zenodo.25132352

MIT license for original code. Atlas data and third-party components retain the terms specified in the restored `THIRD_PARTY_NOTICES.md`. Deterministic in silico research software.
