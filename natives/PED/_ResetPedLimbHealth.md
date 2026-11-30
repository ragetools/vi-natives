---
ns: PED
aliases: ["_RESET_PED_INJURIES"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_PED_LIMB_HEALTH

```c
// 0x2DBA2FFFBC28D8D8
void _RESET_PED_LIMB_HEALTH(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4F10",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144be4400: component 0x15 +0x20 -> +0x68 list of 0x44-byte per-part entries rescaled to the ped's current max health (142b81170, ratio to stored +0x34); called with SET_ENTITY_HEALTH(GET_PED_MAX_HEALTH) and _RESET_PED_STAMINA | third blind reading agrees: _RESET_PED_MAX_HEALTH"
}
```
