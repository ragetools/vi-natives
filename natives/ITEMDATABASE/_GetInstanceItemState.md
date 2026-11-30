---
ns: ITEMDATABASE
aliases: ["GET_IMPOUND_SLOT_STATE"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_STATE

```c
// 0xC61CC6A37AB3C49F
int _GET_INSTANCE_ITEM_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A835C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: instance pool 14a922ec8, returns record +0x40 int, 0 when stale. gamemodes tests the result against 6 and 7."
}
```
