# factory.md

Synthetic sandbox product for the software factory (no real data).

## Repository
- `MartinPodval/sf-t3-sandbox`
- Checkout: `/Users/martin/Programming/Repositories/martinpodval/sf-t3-sandbox`
- Binding files: `AGENTS.md`, every file in `specs/`.

## Gate
`./gate` runs every unit test and compiles every module. CI runs it as the check below, on
ready PRs and on `main`.
gate-check: `gate`

## PR report
`./pr-report`

## Serial files
- `wordstat/cli.py`

## Owner-review triggers
owner-review-paths: `factory.md` `.github/**` `gate` `pr-report`

## Safety
Synthetic text only. There is no real data in this product.

## Running it
`python3 -m wordstat examples/sample.txt`; the lead may run it on files in `examples/`.
