---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_AILERON_BROKEN

```c
// 0x22DE892D5313DC2E
BOOL _IS_ANY_AILERON_BROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88700",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "helper 144aa8f70 unreadable; in the same plane part sweep as 07B4/8753/BA26 beside ARE_PLANE_CONTROL_PANELS_INTACT; shares part-broken helpers 140a57bc0/b70; the part word is a guess | third blind reading agrees: _IS_ANY_AILERON_BROKEN"
}
```
