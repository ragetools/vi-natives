---
ns: GRAPHICS
confidence: rage.tools estimate medium
---
## _ANIMPOSTFX_SET_STRENGTH

```c
// 0xA4D48DB9354B22D2
void _ANIMPOSTFX_SET_STRENGTH(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12590",
 "calls": 146,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ANIMPOSTFX_SET_STRENGTH",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among RESET_ENTITY_ALPHA < RESET_PARTICLE_FX_OVERRIDE < SAVE_HIGH_QUALITY_PHOTO < SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT < ANIMPOSTFX_SET_STRENGTH < ANIMPOSTFX_SET_POTENCY < SET_CAN_AUTO_VAULT_ON_ENTITY < SET_CAN_CLIMB_ON_ENTITY < SET_CARRIABLE_PICKUP_LIGHT; "
}
```
