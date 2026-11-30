---
ns: SCRIPT
aliases: ["_SET_TRACKED_SCRIPT_HASH"]
confidence: rage.tools estimate low
---
## _SET_TARGET_SCRIPT_HASH

```c
// 0x05FF605F3F8037EC
void _SET_TARGET_SCRIPT_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A91500",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_TARGET_SCRIPT_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(int) -> stores global 147bd67cc, read in the module of 0x22975C2F98FC759A's hash map; one caller passes a record's hash field before a lookup; meaning not read"
}
```
