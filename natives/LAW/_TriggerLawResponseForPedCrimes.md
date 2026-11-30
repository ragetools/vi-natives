---
ns: LAW
confidence: rage.tools estimate low
---
## _TRIGGER_LAW_RESPONSE_FOR_PED_CRIMES

```c
// 0xA5A37B524A8B714E
void _TRIGGER_LAW_RESPONSE_FOR_PED_CRIMES(Entity p0, int p1, Entity p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C1B4C0",
 "calls": 5,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "LAW::_TRIGGER_LAW_RESPONSE_FOR_PED_CRIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1b600 resolves both peds and runs 142af52b0 on the law records beside the absolve helpers; scripts call (ped, law, ped, 1, 1) after _SET_CUSTOM_LAW_DISPATCH_RESPONSE or 0x765E."
}
```
