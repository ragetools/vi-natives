---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_INTERACTION_ENABLED

```c
// 0x84E5854E21FEB0E7
BOOL _GET_ENTITY_INTERACTION_ENABLED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0A180",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(dynamic entity, slot<4) -> bool: 143c2ff70 -> 144e511b0(component 1450da490 = 0x21, mask +0x64, slot): bit slot set and not vetoed by the item component's mask (144fa4e80, 14003d990); getter of the slot bits wave-3 _SET_ENTITY_INTERACTION_ENABLED (BEA3, component 0x21) sets; scripts pass slot 2"
}
```
