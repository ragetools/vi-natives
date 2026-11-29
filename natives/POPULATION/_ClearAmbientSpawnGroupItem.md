---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_SPAWN_GROUP_ITEM

```c
// 0xD4FAA52DC6CF1944
void _CLEAR_AMBIENT_SPAWN_GROUP_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD910",
 "calls": 230,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_AMBIENT_SPAWN_GROUP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, item): DAT_14a951d08[group] -> item; FUN_140572990 releases or deletes each spawned entity, FUN_1417e2bb0 resets the item; follows 0x9A558B3E4F762C70(group, item, 0); order conflict: it sits after _CLEAR_PLAYER_INTERACTIVE_FOCUS and F93F/CCFB, so a CLEAR_AMBIENT_ name is out of order; verb unsettled"
}
```
