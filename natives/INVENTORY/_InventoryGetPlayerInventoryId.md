---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_PLAYER_INVENTORY_ID

```c
// 0x5CC9FBE1A2B8EE20
int _INVENTORY_GET_PLAYER_INVENTORY_ID(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A8E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_PLAYER_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (playerCharacterHash) -> int: 143ea7570 140de04a0(inventory manager DAT_14a922bd8, hash) record +0xc, else -1; calls pass \"player_jason\" 0x072B3FF4 and \"player_lucia\" 0xD058819F; differs from _INVENTORY_GET_INVENTORY_OF_CHARACTER (0xE319), so what +0xc is remains open"
}
```
