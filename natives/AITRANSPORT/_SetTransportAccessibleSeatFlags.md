---
ns: AITRANSPORT
aliases: ["_SET_TRANSPORT_ACCESS_STATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_TRANSPORT_ACCESSIBLE_SEAT_FLAGS

```c
// 0x10808EA2BD9E11FA
void _SET_TRANSPORT_ACCESSIBLE_SEAT_FLAGS(Vehicle p0, int flags);
```

## Parameters
* **p0**:
* **flags**:

## Research
```json
{
 "rva": "0x04BF9590",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the transport, checks flags fit the seat count, stores them in the transport's seat data. Script calls it right after SET_TRANSPORT_CONFIG_FLAG(70) and door-lock setup with value 1. | third blind reading agrees: SET_TRANSPORT_ACCESSIBLE_SEAT_FLAGS"
}
```
