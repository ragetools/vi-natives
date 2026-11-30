---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _SET_AREA_DATA_HASH

```c
// 0xAF1936091C11044F
BOOL _SET_AREA_DATA_HASH(int area, Hash key, Hash value);
```

## Parameters
* **area**:
* **key**:
* **value**:

## Return value

## Research
```json
{
 "rva": "0x03C1A550",
 "calls": 89,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143c1d280: same key/value area extension (143c1d200) as _SET_AREA_DATA_BOOL/_INT, inserts a value of its own type; scripts call it next to _SET_AREA_DATA_INT/_BOOL on a new area with hash values.",
 "estimate": "MISC::_SET_AREA_DATA_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1d280(area, key, value): 143c1d200 gets or creates the area's 0x9b key/value extension (vtable 0x146536a90) and inserts a value object of vtable 0x146536bb0 whose isType accepts 3, the type 0x81EB reads; 75 calls (area, 0xC280B494, Method_74(...)); value kind guessed"
}
```
