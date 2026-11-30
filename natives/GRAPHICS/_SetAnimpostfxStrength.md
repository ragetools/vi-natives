---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_SET_STRENGTH"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_ANIMPOSTFX_STRENGTH

```c
// 0xA4D48DB9354B22D2
void _SET_ANIMPOSTFX_STRENGTH(Hash postfxHash, float strength);
```

## Parameters
* **postfxHash**:
* **strength**:

## Research
```json
{
 "rva": "0x03C12590",
 "calls": 146,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, float) queues command 0x14 on the anim-postfx list (FUN_1428e00b0); 145 sites lerp the float over time for a named postfx (e.g. mission_ieufoabductiondamageradiationroom). modpapi _ANIMPOSTFX_SET_STRENGTH does not sort in the window.",
 "estimate": "GRAPHICS::_ANIMPOSTFX_SET_STRENGTH",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among RESET_ENTITY_ALPHA < RESET_PARTICLE_FX_OVERRIDE < SAVE_HIGH_QUALITY_PHOTO < SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT < ANIMPOSTFX_SET_STRENGTH < ANIMPOSTFX_SET_POTENCY < SET_CAN_AUTO_VAULT_ON_ENTITY < SET_CAN_CLIMB_ON_ENTITY < SET_CARRIABLE_PICKUP_LIGHT; "
}
```
