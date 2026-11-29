---
ns: LAW
aliases: ["_ARE_LAW_PEDS_ENABLED_FOR_TRAIN"]
confidence: rage.tools estimate low
---
## _ARE_WITNESSES_ENABLED_FOR_PED

```c
// 0x9CA6B8E35DD3B90E
BOOL _ARE_WITNESSES_ENABLED_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82C50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_ARE_WITNESSES_ENABLED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed) -> bool: 0x143eb8ec0 returns bit 1 of byte +0x13 of the ped law component (0x14053c150); no call site; sorts after ARE_WITNESSES_ACTIVE and before _BLOCK_PED_CRIME_TYPE; what bit 1 means is a guess"
}
```
