---
ns: STATS
confidence: rage.tools exe-ghidra-medium
---
## _STAT_CHARACTER_CONDITION_EVENT

```c
// 0x021990947F4E56D6
void _STAT_CHARACTER_CONDITION_EVENT(int character, Hash condition);
```

## Parameters
* **character**:
* **condition**:

## Research
```json
{
 "rva": "0x04463490",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Posts a two-int stats message (143336340, pool 0x148568a78, vtable 0x1463edca0); gamemodes calls it with a character and Hash(\"Hungry\")/Hash(\"Tired\")/0xC277344C per condition state",
 "estimate": "STATS::_STAT_CHARACTER_CONDITION_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: handler -> 143336340: allocates a message from pool 0x148568a78, ctor 14332da90 stores (arg0, arg1) with vtable 0x1463edca0, posts it via 141158ae0 to the service object 0x14a922f98 (the object A038/382F call); scripts pass (p0->f_14 character id, condition hash) with 0x27E0EA64 Healthy, 0x5864237F Hungry, 0x87D9D8EB Tired; must sort START_SHAPE_TEST_SWEPT_SPHERE..STAT_ID_GET_BOOL,"
}
```
