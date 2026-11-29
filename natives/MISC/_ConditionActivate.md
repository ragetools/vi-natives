---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_ACTIVATE

```c
// 0xDB9375109C264048
unsigned int _CONDITION_ACTIVATE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF5A0",
 "calls": 860,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_ACTIVATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: inserts the hash into active table 0x149df7a28 with the owner thread; engine consumers (0x14285ba40 picks the first (hash,value) pair whose hash is active, location-table field key 0xBD434B39, 0x1450eb610 gates at +0x60/+0x64, 0x1413d0760 tests 0x84BE0827) show a global gating set, but no field or hash resolved to the engine word; order DB93<622C<D0D3 inside COLLECTABLE_INCRE"
}
```
