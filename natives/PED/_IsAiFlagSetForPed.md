---
ns: PED
confidence: rage.tools estimate low
---
## _IS_AI_FLAG_SET_FOR_PED

```c
// 0x8AE0D845F1506E70
BOOL _IS_AI_FLAG_SET_FOR_PED(Entity p0);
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
 "estimate": "PED::_IS_AI_FLAG_SET_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: ped ECS component 0x4c (144ef6380) byte +0x18 bit 5; scripts build a crime-report struct (type_6D86B68876FC2543, the one 0x9D19 takes) when it is 0; the meaning of the flag is unread, the name only states the test"
}
```
