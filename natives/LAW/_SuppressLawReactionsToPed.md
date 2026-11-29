---
ns: LAW
confidence: rage.tools estimate low
---
## _SUPPRESS_LAW_REACTIONS_TO_PED

```c
// 0x7B8DBF7F6AEE79ED
void _SUPPRESS_LAW_REACTIONS_TO_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E927D0",
 "calls": 69,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_LAW_REACTIONS_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e94e80 sets bit 22 of ped law component +0x10; scripts set it with 0x6966, STOP_PED_SPEAKING, DISABLE_PED_PAIN_AUDIO and _ARE_ANY_LAW_PEDS_INVESTIGATING(ped, 1) (a misnamed sibling setter); meaning unread; after SUPPRESS_CRIME_THIS_FRAME"
}
```
