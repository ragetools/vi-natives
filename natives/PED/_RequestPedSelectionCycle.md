---
ns: PED
aliases: ["_UPDATE_PED_SELECTOR_ALT"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_SELECTION_CYCLE

```c
// 0x53FA6326711A0183
BOOL _REQUEST_PED_SELECTION_CYCLE(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17CF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_REQUEST_PED_SELECTION_CYCLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped task 0x1CD: sets request bit 3 (true) or 4 of task+0x130 when list B has >= 2 entries; gamemodes calls with 1/0 on input hashes 0x6136D07B/0x44958A39 then rereads the selection; ordered before NEXT/PICK/PREVIOUS"
}
```
