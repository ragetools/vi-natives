---
ns: PED
confidence: rage.tools estimate low
---
## _SET_EXTRA_ITEM_FOR_PED

```c
// 0x11F70E936A5BD8C4
void _SET_EXTRA_ITEM_FOR_PED(Entity p0, Any* p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C151B0",
 "calls": 48,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_EXTRA_ITEM_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, item-info struct*, int, int): FUN_143c25270 reads an item descriptor (model hash, item key, type hash 0x4A0D7D15, the ITEMDATABASE_FILLOUT_ITEM_INFO struct shape) and applies it through the entity's component (FUN_1450da490, FUN_144fa4cb0); called on the player ped with -1/0; bracket SET_EVENT_TRACKER_FOR_PED..SET_GAMEPLAY_CAM; noun and verb are guesses"
}
```
