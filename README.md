# stagecue

A command-line cue-sheet reviewer for stage managers. It checks a CSV prompt book before rehearsal and produces a compact report of sequence problems.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![MIT](https://img.shields.io/badge/License-MIT-green) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-brightgreen)

## Features

- Reads a simple CSV prompt-book format
- Checks duplicate IDs and missing descriptions
- Flags GO calls without standby and GO-before-standby order
- Writes a Markdown report without changing the source file

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run

```bash
python3 main.py --help
```

## Example

```bash
python3 main.py examples/cues.csv --report cue-report.md
```

## Tests

```bash
python3 -m unittest discover -v
```

## Project layout

```text
main.py · tests/test_main.py · assets/flow.svg
.github/workflows/test.yml
LICENSE
```

## Data and privacy

The program reads local files only. It does not upload records or call a hosted API.

## Contributing

Please include a reproducible example with bug reports. Run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
