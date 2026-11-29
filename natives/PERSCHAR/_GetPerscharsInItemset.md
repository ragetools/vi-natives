---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHARS_IN_ITEMSET

```c
// 0xDECA532CA1D5FD7E
void _GET_PERSCHARS_IN_ITEMSET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BCE250",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "itemset (CItemSet 0x129A1749) -> adds every live entry of pool DAT_14a9ec8f0 (FUN_140445690 handle, FUN_141331840 add) up to 256; scripts then iterate the itemset, keep items of type 13 and treat them as persistent characters (_IS_PERSISTENT_CHARACTER_VALID, _FORCE_DESPAWN_PERSCHAR)"
}
```
