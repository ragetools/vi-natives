---
ns: PED
aliases: ["_IS_AI_FLAG_SET_FOR_PED"]
confidence: rage.tools estimate low
---
## _IS_ALERTED

```c
// 0x8AE0D845F1506E70
BOOL _IS_ALERTED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8B9D0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_ALERTED",
 "estimate_confidence": "low",
 "estimate_evidence": "ped ECS component (index 0x4c) byte +0x18 bit 5, the same function 143ea0360 as 0x1DBE; scripts test tagged barbers/guards and escapes from the law with it; 'alerted' is a guess (bit 4 is 0xAF04)"
}
```
