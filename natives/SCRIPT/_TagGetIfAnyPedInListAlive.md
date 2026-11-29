---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_IF_ANY_PED_IN_LIST_ALIVE

```c
// 0x6E372E2F4153D4BB
BOOL _TAG_GET_IF_ANY_PED_IN_LIST_ALIVE(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466940",
 "calls": 94,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_IF_ANY_PED_IN_LIST_ALIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (list, flags, bool) -> 144475ee0: list record 1417b9080 must be type 0x34D90761 (ped); returns true on the first member for which 144471150 (core of _TAG_IS_VALID: 140437210 ped-ok test with flags, then not dead if arg3) holds; scripts call (list, 1024, 0); operation solid, wording forced by the bracket before _TAG_GET_LIST_COUNT"
}
```
