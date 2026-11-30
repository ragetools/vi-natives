---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _OVERRIDE_PROP_VISIBILITY_GROUP

```c
// 0x7CCAEC052B6D8675
void _OVERRIDE_PROP_VISIBILITY_GROUP(Hash p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0F9D0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_OVERRIDE_PROP_VISIBILITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "141616bc0 group index -> writes byte +0x2c of the 0x30-byte group record in DAT_147528990 and recurses over its children; same tables as 0xB8D9; scripts set groups to 1 in mission cleanup"
}
```
