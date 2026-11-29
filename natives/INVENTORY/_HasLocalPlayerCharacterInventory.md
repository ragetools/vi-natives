---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _HAS_LOCAL_PLAYER_CHARACTER_INVENTORY

```c
// 0xFDF92E7C584EED5A
BOOL _HAS_LOCAL_PLAYER_CHARACTER_INVENTORY();
```

## Return value

## Research
```json
{
 "rva": "0x03E89110",
 "calls": 58,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "INVENTORY::_HAS_LOCAL_PLAYER_CHARACTER_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: inventory manager DAT_14a922bd8 +0x7794 == 1, local player ped DAT_14ab56e38 -> inventory component 1450ab0d0 -> id (vfunc +8) in 0xC0000006..0xC0000008 (1413f4ab0, the range wave 1 read for 0x4C1C as the player-character inventory ids); scripts pair it with 0x4C1C before the Lucia/Jason perschar fallback"
}
```
