---
ns: PLAYER
aliases: ["_GET_TIME_PERIOD_FOR_PLAYER"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_STORY_CHARACTER_TEMPERAMENT_LEVEL

```c
// 0x6FD083FFCF8D1155
int _GET_STORY_CHARACTER_TEMPERAMENT_LEVEL(Hash character);
```

## Parameters
* **character**:

## Return value

## Research
```json
{
 "rva": "0x04502000",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> 0..6: buckets the record float +0x144 (the value _GET_STORY_CHARACTER_TEMPERAMENT_VALUE returns) through a 7-entry table, 6 with no record; shares callees with _IS_STORY_CHARACTER_TEMPERAMENT_HIGH/LOW/MEDIUM; 103 sites pass jason/lucia.",
 "estimate": "PLAYER::_GET_TIME_PERIOD_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player id jason/lucia) -> 0..6: FUN_1445162c0 buckets record float +0x144 through the 7-entry table at manager +0x140 (6 when no record); no string or sibling fixes the noun"
}
```
