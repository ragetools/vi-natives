---
ns: PED
aliases: ["_SET_FORCE_PED_DAMAGE_FLAG"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_VULNERABLE_TO_EXECUTION

```c
// 0x08ADEC6B6C8DF312
void _SET_ENTITY_VULNERABLE_TO_EXECUTION(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6CF0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ENTITY_VULNERABLE_TO_EXECUTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes byte +0x41 of the ped's damage-modifier record (created when true, looked up when false); scripts set 1 before _REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM and on peds left at 99 health."
}
```
