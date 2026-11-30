---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SEND_SIGNAL_TO_PED

```c
// 0x78C7A7C05A6882F3
void _SEND_SIGNAL_TO_PED(Ped p0, Hash signal);
```

## Parameters
* **p0**:
* **signal**:

## Research
```json
{
 "rva": "0x04BD57F0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, hash) -> 144be3ce0: intelligence component 144f013e0 -> 14532e230 object; if ped flags +0x49/+0xd5 bit 2, dispatches event 0x914D1B83 carrying the hash; every call passes finish after CLEAR_PED_TASKS and event-tracker flushes | third blind reading agrees: _SEND_PED_SCRIPTED_RESPONSE_SIGNAL"
}
```
