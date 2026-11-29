---
ns: AITRANSPORT
confidence: rage.tools exe-behaviour-medium
---
## _IS_TRANSPORT_EMPTY

```c
// 0x22214561CB1D710E
BOOL _IS_TRANSPORT_EMPTY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6B90",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145896da0 -> 141ba6170: transport (1407ba630) seat component, loops over every seat (count 144db6280) and returns true only when no seat has an occupant (14503f300) or a ped bound to it (1410eabc0); sorts before _IS_TRANSPORT_SEAT_OCCUPIED"
}
```
