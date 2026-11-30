---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_CARGO_FROM_VEHICLE

```c
// 0x573F8825B35ADF1C
void _CLEAR_CARGO_FROM_VEHICLE(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A7F960",
 "calls": 69,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets/clears flag 0x800 at +0x14 of a vehicle component; when true resets another component and releases the asset tagged hash 'cargo' (0xF225A922); scripts call it after _SET_CARGO_COMPARTMENT_OPEN and cargo transport config. | third blind reading agrees: _CLEAR_CARGO_FROM_VEHICLE"
}
```
