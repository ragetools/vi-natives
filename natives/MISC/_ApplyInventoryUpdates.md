---
ns: MISC
confidence: rage.tools estimate low
---
## _APPLY_INVENTORY_UPDATES

```c
// 0x1CBAF3CD83359F0E
void _APPLY_INVENTORY_UPDATES();
```

## Research
```json
{
 "rva": "0x03E82AB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_APPLY_INVENTORY_UPDATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): empty handler (returns at once); one call in gamemodes after a shared helper; bracket _ADD_INVENTORY_ITEM_TO_PED..ARE_WITNESSES_ACTIVE; the name only keeps the order"
}
```
