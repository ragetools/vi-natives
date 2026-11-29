---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_TIME

```c
// 0x9DE59DC1E06795F6
unsigned int _GET_FACTION_HOSTILITY_TIME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0AC50",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_HOSTILITY_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash) -> uint +4 of the same record (142afc4a0); written with _GET_SECONDS_SINCE_BASE_YEAR by 0x4390F967 (142afc480), set to -1 by 0xC3939178, cleared with +8/+0xC by 0x22F9E656 (event 1, 0); the script tests > 0 and builds a timeout from _GET_STATE_OF_ALL_TERRITORIES (default 72); called per element of the 0x8328 list"
}
```
