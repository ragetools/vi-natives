---
ns: ENTITY
aliases: ["_RESET_ENTITY_TRIGGER_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _FORCE_ENTITY_ANIM_COMPONENT_UPDATE

```c
// 0x624ADDE2767A798D
void _FORCE_ENTITY_ANIM_COMPONENT_UPDATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B2C0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143c1bb20: entity component +0x9c (shared with HAS_ANIM_EVENT_FIRED) gets +0x42c set to the current time, then each flagged slot (+0x1be) is sent message 0x10 via 144e74b90; scripts call it on a ped after giving an item or before an anim scene. | blind second reading: _FORCE_ENTITY_ANIM_UPDATE"
}
```
