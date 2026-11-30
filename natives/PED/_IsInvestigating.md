---
ns: PED
aliases: ["IS_INTERIOR_SCENE"]
confidence: rage.tools estimate low
---
## _IS_INVESTIGATING

```c
// 0xAF04EFE13F20E9E6
BOOL _IS_INVESTIGATING(Ped p0);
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
 "estimate_evidence": "ped ECS component (index 0x4c) byte +0x18 bit 4, sibling of bit 5 read by 0x8AE0/0x1DBE; drug lab script acts only when neither tagged ped has it; not IS_INTERIOR_SCENE (takes a ped)",
 "scripthook_vi_guess": "IS_INTERIOR_SCENE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
