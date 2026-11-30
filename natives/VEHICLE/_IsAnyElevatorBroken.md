---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_ELEVATOR_BROKEN

```c
// 0x07B4887FF02E094C
BOOL _IS_ANY_ELEVATOR_BROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88760",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "plane only (+0xfa==1), 143827d10 walks part array +0x20/+0x28 (stride 0xc), true when any part tests broken; part sweep in smugglerrecoverplane; the part word is a guess | third blind reading agrees: _IS_ANY_ELEVATOR_BROKEN"
}
```
