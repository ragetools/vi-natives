---
ns: INVENTORY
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
 "estimate": "INVENTORY::_APPLY_INVENTORY_UPDATES",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: empty handler (takes the lock and returns); one call in gamemodes after a shared helper; the name only keeps the order between 0x33E8 and ARE_WITNESSES_ACTIVE"
}
```
