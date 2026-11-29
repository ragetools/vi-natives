---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_SLOT_ENTITY

```c
// 0x7ED12AA35AEFA0C9
Any _GET_MOVABLE_LIGHT_SLOT_ENTITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500310",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_SLOT_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot) -> i64: record slot*0x2C0 of DAT_14a02d000+0x10, +0x8; gamemodes UI case 39 pairs it with 0xFBA93D8672D24441(slot)"
}
```
