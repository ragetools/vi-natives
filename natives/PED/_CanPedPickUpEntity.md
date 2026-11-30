---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _CAN_PED_PICK_UP_ENTITY

```c
// 0xFA97E4101A5D2F1E
BOOL _CAN_PED_PICK_UP_ENTITY(Ped p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7270",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "carriable definition of the entity from the carry manager DAT_14ab7f988 (TASK_CARRIABLE path), 141b472d0(ped, entity, def) then ped flag tests 0x3E and 0x18; gamemodes asks it for the player and a world entity",
 "estimate": "PED::_CAN_PED_PICK_UP_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity) -> bool: 144bef070: entity definition 141314150 from the carry manager DAT_14ab7f988, 141b472d0(ped, entity, def) then ped flag tests 0x3e (peds) and 0x18; 0x249E/0x8867 run the same test from a hash or an item key; \"pick up\" from the earlier estimate and FIND_ALL_ATTACHED_CARRIABLE_ENTITIES nearby"
}
```
