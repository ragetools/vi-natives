---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _SET_AMBIENT_SPAWN_GROUP_DENSITY

```c
// 0x3EE8264B24D69DA8
void _SET_AMBIENT_SPAWN_GROUP_DENSITY(int group, float density);
```

## Parameters
* **group**:
* **density**:

## Research
```json
{
 "rva": "0x04506100",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(group, float): writes +0x10C of spawn group 0x14a951d08[group]; scripts pass 0.05/0.1 then call 0xD191 to populate the group",
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_DENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group,float) -> FUN_144512a20 writes the float at +0x10c of group DAT_14a951d08[group] (bounds DAT_14a951d10); callers pass 0.05/0.1/0.9 and then call 0xD19125F05C349A7D (populate the group) on the same index from 0xE8A7CD184204D724"
}
```
