---
ns: MISC
aliases: ["_GET_AREA_DATA_AS_STRUCT"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_AREA_DATA_CUSTOM_STRUCT

```c
// 0xDFE36C8616E5495D
BOOL _GET_AREA_DATA_CUSTOM_STRUCT(int area, int key, Any* outStruct);
```

## Parameters
* **area**:
* **key**:
* **outStruct**:

## Return value

## Research
```json
{
 "rva": "0x03C19270",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Area key/value extension 0x9b like _GET_AREA_DATA_*: dispatches on the script struct's type hash and copies a typed record value into it (e.g. BasketballHoop); returns found.",
 "estimate": "MISC::_GET_AREA_DATA_AS_STRUCT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1fab0(area, key, struct*): dispatches on the script struct's type hash (+0x18: 0xB32F90B2, 0xC53E4672, 0xF493F93D, 0x2AB6B741, 0xC72D7977...) to typed readers of the area's key/value extension 0x9b (14186bbc0 = 144f1f810 area -> 144f93d60 type 0x9b); family with 0x81EB/0xE147 and setters 0xAF19/0xB3A3; noun AREA_DATA chosen to sort between _GET_ACTIVE_MAP_STATE and _GET_CAR_ENT"
}
```
