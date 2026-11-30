---
ns: PATH
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ROUTE_IN_GPS_SLOT_ENABLED

```c
// 0x6EE1E720B7892B16
void _SET_ROUTE_IN_GPS_SLOT_ENABLED(int slot, BOOL toggle);
```

## Parameters
* **slot**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C15D80",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "gets the GPS manager and slot record (shared with _IS_ROUTE_IN_GPS_SLOT_PENDING/_STOP_ROUTE_IN_GPS_SLOT) and writes a byte of the slot; scripts guard with 0xA6B3CD9B(slot) and disable slot 1 while towing | third blind reading agrees: _SET_ROUTE_IN_GPS_SLOT_ACTIVE"
}
```
