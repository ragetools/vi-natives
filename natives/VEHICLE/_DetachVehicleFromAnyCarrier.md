---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _DETACH_VEHICLE_FROM_ANY_CARRIER

```c
// 0xC6FD67CD328ED51C
void _DETACH_VEHICLE_FROM_ANY_CARRIER(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A806F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Takes the vehicle's attach parent (attach component +0x40), the parent's gadget at +0xb0 of 144e4f2e0, walks its list (+0xd00 count, stride 0x90) and sets the detach byte +0x91 of entries holding this vehicle; scripts call it with SET_VEHICLE_DISABLE_TOWING. | blind second reading: _DETACH_VEHICLE_FROM_ANY_PARENT"
}
```
