---
ns: SCRIPT
aliases: ["REGISTER_SCRIPT_RESOURCE"]
confidence: rage.tools estimate low
---
## _REGISTER_HASH_CALLBACK

```c
// 0xBAEC6F3F2E276FB6
void _REGISTER_HASH_CALLBACK(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04460C20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_HASH_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds or inserts the hash in table 147bc47a8 and appends the delegate to its list using the delegate-list helpers of _REGISTER_ON_DOOR_FLAG_CHANGED; only a native.cs wrapper calls it"
}
```
