---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_SCRIPT_CONTROL_OF_ELEVATOR

```c
// 0x56A85F0636EC3719
void _CLEAR_SCRIPT_CONTROL_OF_ELEVATOR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18B10",
 "calls": 33,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_SCRIPT_CONTROL_OF_ELEVATOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (elevator hash): FUN_142c10880 removes the elevator's entry from the hash map DAT_149eddd18/20; scripts call it right after _CLEAR_ELEVATOR_QUEUE and then zero their elevator variable; between _CLEAR_SCRIPT_AREA_EVENT_TRIGGER and _CLEAR_SCRIPT_AREA_OF_ENTITIES no elevator name fits, so one of those first-pass names or this reading is off"
}
```
