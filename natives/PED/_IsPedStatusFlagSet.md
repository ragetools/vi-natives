---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_STATUS_FLAG_SET

```c
// 0x1DBE99FD7A931702
BOOL _IS_PED_STATUS_FLAG_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C100",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_STATUS_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bit 5 of byte +0x18 of the ped's ECS component 0x06 (144ef6380), sibling of 0xAF04 (bit 4)"
}
```
