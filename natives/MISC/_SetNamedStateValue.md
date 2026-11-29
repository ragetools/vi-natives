---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_NAMED_STATE_VALUE

```c
// 0x5E0E983A5EDC26DE
void _SET_NAMED_STATE_VALUE(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7750",
 "calls": 137,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_NAMED_STATE_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash): FUN_144be2660 looks the first hash up in DAT_14ab77b90 (the map the maps call the input-action registry) and for an object of kind 1 calls vfunc +0x50 with the second; none of the 26 argument hashes (0xF9333451, 0xF4051205, 0x9BC72F84, 0xBC87004F...) resolves through the text table; unsettled"
}
```
