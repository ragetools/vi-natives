---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_DAMAGE_STATE_OF_PED

```c
// 0xDFF0F2C237224174
void _RESET_DAMAGE_STATE_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD60B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_DAMAGE_STATE_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> void: ped component (1407ba8d0, class 0x60000 slot 0xe) +0x650 = 0; scripts call it on two peds before 0x67CE (estimated CLEAR_PED_LAST_DAMAGE_BONE); field meaning not identified"
}
```
