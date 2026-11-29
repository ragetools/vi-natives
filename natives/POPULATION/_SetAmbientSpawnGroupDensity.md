---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_AMBIENT_SPAWN_GROUP_DENSITY

```c
// 0x3EE8264B24D69DA8
void _SET_AMBIENT_SPAWN_GROUP_DENSITY(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506100",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_DENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group,float) -> FUN_144512a20 writes the float at +0x10c of group DAT_14a951d08[group] (bounds DAT_14a951d10); callers pass 0.05/0.1/0.9 and then call 0xD19125F05C349A7D (populate the group) on the same index from 0xE8A7CD184204D724"
}
```
