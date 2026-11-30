---
ns: ENTITY
aliases: ["_CLEAR_DYNAMIC_ENTITY_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_PINNED_MAP_ENTITY_STATE

```c
// 0x765B9BD2CFF1E0E3
void _CLEAR_PINNED_MAP_ENTITY_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C127F0",
 "calls": 132,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_PINNED_MAP_ENTITY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "entity -> 1458712a0: finds its state component; if +0x100 set marks +0x101, else looks the +0x280 hash up in map 1492ab2e8 and releases it via 1401611a0; scripts always call it on pinned map entities before 0x6CAF, 0x3C83 and 0x78CF."
}
```
