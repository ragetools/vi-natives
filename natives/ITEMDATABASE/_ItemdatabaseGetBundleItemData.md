---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_BUNDLE_ITEM_ACQUIRE_COST"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_BUNDLE_ITEM_DATA

```c
// 0xA3D6688E35566E81
BOOL _ITEMDATABASE_GET_BUNDLE_ITEM_DATA(Hash bundle, int index, Any* outData, int p3);
```

## Parameters
* **bundle**:
* **index**:
* **outData**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8D400",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Bundle lookup shared with _GET_BUNDLE_INFO/_IS_BUNDLE_VALID; index < u16 +0x20, copies the 0x30-byte entry (item hash, flags, index) and its cost list (struct 0x65AD5425); script loops index < bundle count.",
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_BUNDLE_ITEM_ACQUIRE_COST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int, &struct, int): reads the acquire-cost table DAT_14abb9aa8 (as _ITEMDATABASE_GET_ACQUIRE_COSTS_COUNT does) and fills a struct of type 0x65AD5425; sorts after _ITEMDATABASE_GET_BUNDLE_INFO"
}
```
