---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _REPORT_EVENT_TO_PED

```c
// 0x8C75F7D783AEE16E
void _REPORT_EVENT_TO_PED(Ped p0, Ped sourcePed, Ped targetPed, int eventType, Hash p4, int p5);
```

## Parameters
* **p0**:
* **sourcePed**:
* **targetPed**:
* **eventType**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C11790",
 "calls": 238,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "Allocates an AI event (helper shared with _TASK_INTIMIDATED_2) from source ped, type (0x29 forces a hash) and target, sets +0xc8/+0xc4, queues it on the first ped; scripts pass reaction types 22/25 to perschar/guard peds. | blind second reading: _REPORT_PED_REACTION_EVENT"
}
```
