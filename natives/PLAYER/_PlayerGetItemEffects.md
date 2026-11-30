---
ns: PLAYER
aliases: ["_PLAYER_GET_ITEM_INFO"]
confidence: rage.tools exe-ghidra-consensus
---
## _PLAYER_GET_ITEM_EFFECTS

```c
// 0x5A61BC091BDB0458
void _PLAYER_GET_ITEM_EFFECTS(Hash item, Any* outEffects);
```

## Parameters
* **item**:
* **outEffects**:

## Research
```json
{
 "rva": "0x03E8EA20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, &out): walks the record's effect id list (+0x50/+0x58) through the effect lookup shared with ITEMDATABASE_FILLOUT_ITEM_EFFECT_ID_INFO and keeps up to 3 (id, value) slots, copying 24 bytes out; scripts test f_0. | blind second reading: _PLAYER_GET_ITEM_EFFECTS"
}
```
