---
ns: POPULATION
aliases: ["_SET_AMBIENT_SPAWN_GROUP_ITEM_ENABLED"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_AMBIENT_SPAWN_GROUP_ENTRY_ENABLED

```c
// 0x9A558B3E4F762C70
void _SET_AMBIENT_SPAWN_GROUP_ENTRY_ENABLED(int group, int entry, BOOL toggle);
```

## Parameters
* **group**:
* **entry**:
* **toggle**:

## Research
```json
{
 "rva": "0x04506150",
 "calls": 281,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(group, entry, bool): sets entry +0x5D of spawn group child, despawning its 0x1C-byte spawn records when false; entry index from 0xA3C8(coords, group); followed by 0xD4FA(group, entry)",
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_ITEM_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group index, child index, bool): FUN_145e53b40 -> FUN_1417e2ae0 sets child +0x5D, despawning its 0x1C-byte entries when false; child index from 0xA3C8; noun unsettled"
}
```
