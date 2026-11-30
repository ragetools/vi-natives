---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_PERSONALITY

```c
// 0x769471CF0B53E802
void _CLEAR_PED_PERSONALITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83150",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_PERSONALITY",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves entity, same ECS component (0x14179bba0) and zeroes the hash at +0x20; a script calls 0xB565357909C05D62(ped,value) when set and this when not, so it clears that setter's value"
}
```
