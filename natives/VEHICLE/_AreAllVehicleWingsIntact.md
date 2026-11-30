---
ns: VEHICLE
aliases: ["_ARE_ALL_WINGS_OF_PLANE_INTACT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_ALL_VEHICLE_WINGS_INTACT

```c
// 0x203C27638DCA7EED
BOOL _ARE_ALL_VEHICLE_WINGS_INTACT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7EB90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same model-part loop and shared helpers as ARE_ALL_VEHICLE_WINDOWS_INTACT/PLANE_CONTROL_PANELS_INTACT; true if all parts intact. Plane-damage query in smuggler scripts. Part kind a guess. | third blind reading agrees: _ARE_ALL_VEHICLE_WINGS_INTACT"
}
```
