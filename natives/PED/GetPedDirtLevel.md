---
ns: PED
confidence: rage.tools estimate low
---
## GET_PED_DIRT_LEVEL

```c
// 0xE9FD50E9639E69CC
float GET_PED_DIRT_LEVEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC4C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::GET_PED_DIRT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: ped -> float: comp FUN_144e726b0, FUN_142969520(+8, index +0x154); a club conversation tests the player <= 0.5; RDR2 name, untaken, sorts _GET_PED_DESIRED_HEADING < it < _GET_PED_DRUNK_LEVEL; dirt is unproven"
}
```
