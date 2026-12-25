# comeapp-official.github.io

[![CI](https://github.com/comeapp-official/comeapp-official.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/comeapp-official/comeapp-official.github.io/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Static GitHub Pages site for **[https://comeapp-official.github.io/](https://comeapp-official.github.io/)** hosting two zero-upload browser utilities for [Come App (come.app)](https://come.app/):

1. **Local `Come.apk` SHA-256 Verifier** (`#apk-verify`) — verifies byte size, ZIP/APK header, and `SHA-256` locally via Web Crypto API against the official `v1.14` manifest from [`come-apk-verify`](https://github.com/comeapp-official/come-apk-verify).
2. **Interactive T20 / IPL Fantasy Points Calculator** (`#points-calc`) — computes itemized T20 fantasy points using the standardized rules from [`ipl-fantasy-scoring`](https://github.com/comeapp-official/ipl-fantasy-scoring).

## Testing Locally

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
