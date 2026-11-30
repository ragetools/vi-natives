---
ns: MISC
confidence: rage.tools estimate low
---
## _CONNECT_ID_TO_SECONDARY_GUID

```c
// 0x62DA3479F92C2A34
void _CONNECT_ID_TO_SECONDARY_GUID(int p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A7FFA0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "MISC::_CONNECT_ID_TO_SECONDARY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "144ab9f10 keys the id in a 400-stride map DAT_14a922ef8 and stores four ints; gamemodes calls it with the four ints of a 16-byte value and again with zeros when the source list is empty (reset). Same shape as 0x161F."
}
```
