---
ns: PED
aliases: ["_SET_ITEM_COUNT_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_INTERACTION_ANIM_NODE

```c
// 0xB6F2FCB5C3519AD7
void _SET_INTERACTION_ANIM_NODE(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD7370",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_INTERACTION_ANIM_NODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Gets or creates a per-entity component (140e34740, ped/vehicle/object paths) and stores a keyed int (142fec7d0); shared.cs passes two ints from a script record. Noun is a guess."
}
```
