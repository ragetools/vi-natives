---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_PICKUP_HASH_ENABLED

```c
// 0x8E1A2837A38068D9
BOOL _GET_PICKUP_HASH_ENABLED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C13AC0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_PICKUP_HASH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, byte) -> looks hash up in global map DAT_14aae3828 (0x90-byte groups); true when entry +5 == type and bit0 of +4 set; gamemodes calls it with (id, 1) to gate a method; between GET_OFFSET_FROM_COORD... and GET_PICKUP_OBJECT."
}
```
