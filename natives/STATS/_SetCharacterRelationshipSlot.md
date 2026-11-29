---
ns: STATS
confidence: rage.tools estimate low
---
## _SET_CHARACTER_RELATIONSHIP_SLOT

```c
// 0xCCFB5B184D9361EA
void _SET_CHARACTER_RELATIONSHIP_SLOT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FD680",
 "calls": 689,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_SET_CHARACTER_RELATIONSHIP_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (characterHash, slot 0..7, hash): FUN_141b36c20 finds the character in DAT_14a94b7a8, FUN_141171240(entry+0x10, slot, value); order conflict: it must sort after F93F and before DISABLE_AMBIENT_ROAD_POPULATION (0x44FE260), which a SET_ name cannot; true verb unknown"
}
```
