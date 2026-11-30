---
ns: PED
aliases: ["_WAS_PED_DISTURBED"]
confidence: rage.tools estimate low
---
## _WAS_PED_ALLOCATED_AS_AMBIENT

```c
// 0x705DA09365327E60
BOOL _WAS_PED_ALLOCATED_AS_AMBIENT(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BDCCE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_WAS_PED_ALLOCATED_AS_AMBIENT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdd8d0 returns bit 7 of byte +0xe46 of ped component 0x25. The one call skips faction peds that are occluded and for which this is true when picking a perschar; meaning a guess."
}
```
