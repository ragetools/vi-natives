---
ns: MISC
aliases: ["_FIND_CLOSEST_LOCATION_OF_TYPE_FILTERED"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAGS

```c
// 0xC805F4D4FABB1B87
int _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAGS(Vector3 coords, float radius, Hash type, int flags, int flags2);
```

## Parameters
* **coords**:
* **radius**:
* **type**:
* **flags**:
* **flags2**:

## Return value

## Research
```json
{
 "rva": "0x03CD05D0",
 "calls": 16,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "Feeds the same closest-location search as _FIND_CLOSEST_LOCATION_OF_TYPE with coords, radius (squared), type and two flag masks; scripts pass entity coords, 225/5000, a type hash and bit-built masks, and test the result for 0. | adjudicated (new)"
}
```
