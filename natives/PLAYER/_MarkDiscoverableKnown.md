---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _MARK_DISCOVERABLE_KNOWN

```c
// 0xC4ED6B529523720E
void _MARK_DISCOVERABLE_KNOWN(int player, int type, int nameHash);
```

## Parameters
* **player**:
* **type**:
* **nameHash**:

## Research
```json
{
 "rva": "0x04503EF0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Runs _MARK_DISCOVERABLE_DISCOVERED's add on the discoverable table, then clears byte +5 of that entry and frees it when empty; scripts call it with GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY results once the name is discovered.",
 "estimate": "PLAYER::_MARK_DISCOVERABLE_KNOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, type, name hash) -> void: FUN_1445151a0 does 0x99F1's FUN_142847290 add, then thunk FUN_143600920 clears byte +5 (an unseen flag) of the same entry and drops it when empty; scripts pass type 3 with _GET_DISCOVERABLE_NAME_HASH_FOR_MODEL of mission peds; \"known without notice\" is inferred"
}
```
