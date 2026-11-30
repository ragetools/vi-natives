---
ns: SCRIPT
aliases: ["_0x88FE6F8BBBDA6E46"]
confidence: rage.tools estimate low
---
## _REMOVE_LIST_ENTRY

```c
// 0x88FE6F8BBBDA6E46
void _REMOVE_LIST_ENTRY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2120",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_REMOVE_LIST_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f1fa0(int): queues a 0x10-byte command holding the int on the same lock-free manager queue (FUN_1404c2ba0) that 0x99E3 adds coords to; shared removes entry index p1 and decrements its count right after"
}
```
