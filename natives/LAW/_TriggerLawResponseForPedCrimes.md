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
 "estimate_evidence": "confidence:low: (ped, faction hash, ped, bool, bool): 143c1b600 resolves both peds and jumps to 142af52b0 beside the absolve helpers; scripts call (PLAYER, law, PLAYER, 1, 1) right after 0x765E (ADD_CRIME_WITNESS estimate); effect not traced; sorts after the SET_ rows and before UNREGISTER_"
}
```
