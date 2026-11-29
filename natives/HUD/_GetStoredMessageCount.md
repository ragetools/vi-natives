---
ns: HUD
confidence: rage.tools estimate low
---
## _GET_STORED_MESSAGE_COUNT

```c
// 0xF5680C120E9A5A0A
unsigned int _GET_STORED_MESSAGE_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF610",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_GET_STORED_MESSAGE_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_142f6ff40(DAT_149e24dc8, type): per-type counters +8+4*type (types 0 and 5 raw, others plus +0x1c); DAT_149e24dc8 is a 100-entry ring (+0xd0, head +0x714, count +0x718) that UI message posting (FUN_14225cb60 -> FUN_141ca1cd0) and 0x14EE feed, a message history like GTA V's brief; gamemodes calls it for a tab type and for 5 before 0x6F0B"
}
```
