---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_INVENTORY_ITEM_GUID

```c
// 0xCF9E785D13044A44
Entity _GET_INVENTORY_ITEM_GUID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A834A0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_GET_INVENTORY_ITEM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> guid: record pool DAT_14a922ec8 (index<<8 | generation), returns record+0x8 (16 bytes); result feeds 0xC2FB115B1654CE7E and 0xFDE509DAE3D96C66; same pool as 0xD5EB6B16E95E5493"
}
```
