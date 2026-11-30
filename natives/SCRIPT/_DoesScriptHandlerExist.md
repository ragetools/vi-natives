---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _DOES_SCRIPT_HANDLER_EXIST

```c
// 0x9552894B7CC68A7F
BOOL _DOES_SCRIPT_HANDLER_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FE5C0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_DOES_SCRIPT_HANDLER_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "(id) -> bool: scans the 0x18-byte table 0x147BC4E38 (count 0x147BC4E34) for entry +0 == id and returns ref count +8 > 0; shared.cs calls _FIND_SCRIPT_HANDLER only when it is false; 0x43DE decrements the same count"
}
```
