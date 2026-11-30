---
ns: ENTITY
aliases: ["_GET_OPTIMAL_CARRY_CONFIG", "_GET_CURRENT_SLOT_HANDLE_OF_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_CURRENT_OPTIMAL_CARRY_CONFIG

```c
// 0x1B73B694CB0FF758
Hash _GET_CURRENT_OPTIMAL_CARRY_CONFIG(Entity p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x03C09480",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143c31250: dynamic entity, slot<3, carriable manager 0x14ab7f988 (functions TASK_CARRIABLE uses) picks a carry config; result passed straight to TASK_CARRIABLE as its config arg. modpapi calls it _GET_OPTIMAL_CARRY_CONFIG (out of window).",
 "estimate": "ENTITY::_GET_CURRENT_SLOT_HANDLE_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<3) -> int: 143c31250: 140a34eb0(DAT_14ab7f988, entity, slot), then 14120a580 turns it into a script handle; one call with slot 0; manager unknown; placeholder sorting after 4382 and before GET_DEADEYE_ABILITY_DEPLETION_DELAY"
}
```
