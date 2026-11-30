---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_PRESSING_HORN

```c
// 0x379EC409C764E2E7
BOOL _IS_PED_PRESSING_HORN(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1390",
 "calls": 125,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> event history component (slot 0x2b) holds event type 0xc5 within 250 ms (shared with _GET_HAS_PED_RECEIVED_EVENT_RECENTLY); used on the player beside GET_VEHICLE_PED_IS_USING before conversations; event type guessed | third blind reading agrees: _IS_PED_PRESSING_HORN"
}
```
