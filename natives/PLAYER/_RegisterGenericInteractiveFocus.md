---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_GENERIC_INTERACTIVE_FOCUS

```c
// 0x2C9D74213EE6EBC6
unsigned int _REGISTER_GENERIC_INTERACTIVE_FOCUS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04504AD0",
 "calls": 929,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_REGISTER_GENERIC_INTERACTIVE_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> id: FUN_141be4e80 builds the same descriptor from a struct (entity or coords, flag f_22, int f_28, preset \"focus_default\" 0x2B87C557) and registers it like 0xB25C; released by _UNREGISTER_INTERACTIVE_FOCUS; REGISTER_E < REGISTER_G < REGISTER_INTERACTION_G keeps order"
}
```
