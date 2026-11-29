---
ns: PED
confidence: rage.tools estimate low
---
## _SEND_SIGNAL_TO_PED

```c
// 0x78C7A7C05A6882F3
void _SEND_SIGNAL_TO_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD57F0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SEND_SIGNAL_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, hash (finish 0xCB6420E3 in every call) -> FUN_144be3ce0: intelligence FUN_144f013e0 -> FUN_14532e230 object; if ped flags +0x49/+0xd5 bit 2, dispatches event 0x914D1B83 (FUN_1402e5b80), then FUN_1413fb1b0 stores the hash at +0xf90 and sets +0x12db bit 3; called with _EVENT_FLUSH_ALL_EVENT_TRACKERS and CLEAR_PED_TASKS"
}
```
