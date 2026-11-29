---
ns: PED
aliases: ["IS_INTERIOR_SCENE"]
confidence: rage.tools estimate low
---
## _IS_INVESTIGATING

```c
// 0xAF04EFE13F20E9E6
BOOL _IS_INVESTIGATING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8BE50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_INVESTIGATING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bit 4 of byte +0x18 of the ped's ECS component 0x06 (144ef6380); 0x1DBE reads bit 5 of the same byte; word from the model estimate, sorts after IS_INTERIOR_READY",
 "scripthook_vi_guess": "IS_INTERIOR_SCENE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
