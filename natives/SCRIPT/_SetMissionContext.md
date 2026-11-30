---
ns: SCRIPT
aliases: ["_SET_NPC_TUNING_PRESET"]
confidence: rage.tools estimate low
---
## _SET_MISSION_CONTEXT

```c
// 0xB51AA43C1C6F19CA
void _SET_MISSION_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD74E0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_MISSION_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the sorted 0x88-byte record table 0x14a9e8a30 for the hash and makes it the current record (0x146dd5860); scripts pass a hash at activity start (clublaunchparty, keysbosscleanup)."
}
```
