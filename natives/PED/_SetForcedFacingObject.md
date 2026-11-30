---
ns: PED
aliases: ["_SET_GAME_OBJECT_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_FORCED_FACING_OBJECT

```c
// 0x1782B2A3176DB5F1
void _SET_FORCED_FACING_OBJECT(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F920",
 "calls": 37,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_FORCED_FACING_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,object): same ped component 0x20043: stores the object's pool handle at +0x418, unregistering the previous object's entry and resetting the target slots; scripts clear it with a null handle on the player and another ped."
}
```
