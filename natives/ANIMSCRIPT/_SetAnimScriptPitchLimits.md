---
ns: ANIMSCRIPT
aliases: ["_SET_ENTITY_COMPONENT_LEVEL_3"]
confidence: rage.tools estimate low
---
## _SET_ANIM_SCRIPT_PITCH_LIMITS

```c
// 0xC20A8681434F3F40
void _SET_ANIM_SCRIPT_PITCH_LIMITS(Any* p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03182960",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ANIM_SCRIPT_PITCH_LIMITS",
 "estimate_confidence": "low",
 "estimate_evidence": "writes two floats at entity component 0x11 +0xb0/+0xb4 (fourth of four slots; 1E25 +0x88, 5320 +0x94, 0FB5 +0xa0); purpose of the slots unknown"
}
```
