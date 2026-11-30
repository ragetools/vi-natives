---
ns: MISC
aliases: ["_GET_KEYED_STATE"]
confidence: rage.tools estimate low
---
## _GET_LAST_ASSIGNED_STATE

```c
// 0xC15ACC90F5FD6D94
int _GET_LAST_ASSIGNED_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B4B0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_LAST_ASSIGNED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the key hash up in a swiss hash table (DAT_1475289b8/c0) and returns its stored state hash, 0 if absent; scripts compare it with a wanted state and call setter 0xD8D86CF6 when it is 0 or 0x922EDF8C. Subsystem unresolved; noun picked to fit the sort window."
}
```
