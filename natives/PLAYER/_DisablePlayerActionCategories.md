---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _DISABLE_PLAYER_ACTION_CATEGORIES

```c
// 0xC42B2DC782D405C1
void _DISABLE_PLAYER_ACTION_CATEGORIES(int mask);
```

## Parameters
* **mask**:

## Research
```json
{
 "rva": "0x044FE380",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(mask): global byte 0x149E24F51 |= mask, never cleared here; clubdeal passes 8 when the deal turns into a shootout or the player leaves the area; what the bits gate is unknown | third blind reading agrees: _DISABLE_PLAYER_ACTION_FLAGS"
}
```
