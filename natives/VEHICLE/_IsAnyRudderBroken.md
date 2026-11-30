---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_RUDDER_BROKEN

```c
// 0xBA26F0546829725B
BOOL _IS_ANY_RUDDER_BROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88880",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "plane only, 140a57af0 walks part array +0x60/+0x68 with the any-broken test; scripts use it as the fallback of 0x7B70; the part word is a guess | third blind reading agrees: _IS_ANY_RUDDER_BROKEN"
}
```
