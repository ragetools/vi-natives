---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_AMBIENT_SPAWN_GROUP_ITEM

```c
// 0xD4FAA52DC6CF1944
void _CLEAR_AMBIENT_SPAWN_GROUP_ITEM(int group, int item);
```

## Parameters
* **group**:
* **item**:

## Research
```json
{
 "rva": "0x044FD910",
 "calls": 230,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(group, item): DAT_14a951d08[group] item; FUN_140572990 + FUN_14025f410 release/delete each spawned 0x1C-byte entry; scripts call it with 0xE8A7/0xA3C8 results after 0x9A55(group,item,0), beside _CLEAR_AMBIENT_SPAWN_GROUP_ENTRY",
 "estimate": "POPULATION::_CLEAR_AMBIENT_SPAWN_GROUP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, item): DAT_14a951d08[group] -> item; FUN_140572990 releases or deletes each spawned entity, FUN_1417e2bb0 resets the item; follows 0x9A558B3E4F762C70(group, item, 0); order conflict: it sits after _CLEAR_PLAYER_INTERACTIVE_FOCUS and F93F/CCFB, so a CLEAR_AMBIENT_ name is out of order; verb unsettled"
}
```
