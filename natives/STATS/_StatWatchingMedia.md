---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_WATCHING_MEDIA

```c
// 0x9B59BE8D75811EA2
void _STAT_WATCHING_MEDIA(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044647F0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_WATCHING_MEDIA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 143330040 posts a one-byte stats message; program 0x23EB4280 calls it with 1 and with 0 around radio-station code; guess"
}
```
