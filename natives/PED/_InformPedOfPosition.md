---
ns: PED
confidence: rage.tools estimate low
---
## _INFORM_PED_OF_POSITION

```c
// 0x18CF65CAE4C1D544
void _INFORM_PED_OF_POSITION(int p0, float p1, float p2, float p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03E891B0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_INFORM_PED_OF_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, x, y, z, ped) void: 143eaea90 finds id in table 0x149dc5d20 (143909240), 1439092f0/1439093b0 reset it, resolves the ped (FUN_14526e340) and its component 144da28f0, then 1439084a0(entry, scaled position, flag); one caller with blackboard natives; naming follows the earlier estimate"
}
```
