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
 "estimate_evidence": "Dynamic entity + item-info struct (model hash, item key, type hash) + two ints; scripts fill the struct then call it on PLAYER_PED_ID and loot peds beside _SET_LOOT_CASH_AMOUNT. Twin of 6DDF."
}
```
