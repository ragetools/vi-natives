---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_ENTITY_FROM_TRACKING_TRAILS

```c
// 0x28C3B21AA7D91029
void _REMOVE_ENTITY_FROM_TRACKING_TRAILS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10FC0",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(entity) -> 14015bcb0 on manager DAT_14a922bd0, the manager _ADD_ENTITY_TRACKING_TRAILS (3c04830 -> 143c38b20 -> 1400158e0) adds the entity to; sorts after _REMOVE_ENTITY_FROM_ENTITY_MASK and before _REMOVE_ENTITY_TAG, which REMOVE_ENTITY_TRACKING_TRAILS would not"
}
```
