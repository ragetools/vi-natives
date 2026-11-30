---
ns: STREAMING
aliases: ["RELEASE_MISSION_ASSET"]
confidence: rage.tools estimate low
---
## _RELEASE_ASSET_GROUP

```c
// 0xA5E119F695244DFB
void _RELEASE_ASSET_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD5B90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_RELEASE_ASSET_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches sorted table 0x1492e2808 (0x38-byte entries) for the id and, if found and not pending, queues it on release lists 0x1492e1db0/de0; called once from a class destructor-like Method_4(this.f_C)."
}
```
