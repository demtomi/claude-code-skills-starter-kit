# Deprecated Packages Reference

Common deprecated packages across ecosystems. The audit script checks for these automatically. Add entries here to extend coverage.

## Node.js

| Package | Replacement | Notes |
|---|---|---|
| request | node-fetch, undici, or axios | Deprecated since 2020, no longer maintained |
| node-uuid | uuid | Renamed package |
| nomnom | commander or yargs | Unmaintained |
| istanbul | nyc or c8 | Succeeded by nyc |
| tslint | eslint + typescript-eslint | TSLint deprecated in 2019 |
| popper.js | @popperjs/core | Renamed in v2 |
| express-validator-legacy | express-validator v6+ | Legacy fork |

## Python

| Package | Replacement | Notes |
|---|---|---|
| nose | pytest | Nose has been in maintenance mode since 2015 |
| optparse | argparse | argparse is in stdlib and preferred |
| imp | importlib | imp deprecated since Python 3.4 |
| pycrypto | pycryptodome or cryptography | pycrypto is unmaintained and has known vulnerabilities |
| fabric (v1) | fabric2 | Major rewrite in v2 |

## Go

| Package | Replacement | Notes |
|---|---|---|
| github.com/pkg/errors | stdlib errors + fmt.Errorf %w | Go 1.13 added error wrapping to stdlib |
| io/ioutil | io and os packages | Deprecated in Go 1.16 |

## How to Add Entries

1. Add the package to the table above
2. Add the package name and fix message to the `DEPRECATED` dict in `audit_deps.py`
3. Both locations should stay in sync
