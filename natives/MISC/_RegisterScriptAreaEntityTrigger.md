---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _REGISTER_SCRIPT_AREA_ENTITY_TRIGGER

```c
// 0x3416604EA3AAF407
void _REGISTER_SCRIPT_AREA_ENTITY_TRIGGER(int p0, Hash trigger, int area, Entity p3, int flags);
```

## Parameters
* **p0**:
* **trigger**:
* **area**:
* **p3**:
* **flags**:

## Research
```json
{
 "rva": "0x03C1A1C0",
 "calls": 589,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "143c1df70: resolves entity and area, builds {p0, current script, trigger, flags} and registers it (142b00cc0); scripts pass (0, hash, _TAG_GET_AREA(hash), PLAYER_PED_ID, 0); 0x3354 removes it by (0, hash). | blind second reading: _REGISTER_ENTITY_WITH_SCRIPT_AREA"
}
```
