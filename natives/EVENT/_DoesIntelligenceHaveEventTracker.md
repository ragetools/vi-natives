---
ns: EVENT
confidence: rage.tools estimate low
---
## _DOES_INTELLIGENCE_HAVE_EVENT_TRACKER

```c
// 0x2AD891B27C2BC0F0
BOOL _DOES_INTELLIGENCE_HAVE_EVENT_TRACKER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C076B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "EVENT::_DOES_INTELLIGENCE_HAVE_EVENT_TRACKER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, index) -> bool: component 144fdf400 qword +0xbf0+index*8 != 0, the four ped event trackers (_SET_EVENT_TRACKER_FOR_PED; FLUSH_ALL flushes all four, FLUSH_PED_RESPONSE +0xc08 = index 3, which scripts pass); the code is clear, but DOES_PED_ cannot sort before DOES_PARTICLE_FX_LOOPED_EXIST, so the noun is forced"
}
```
