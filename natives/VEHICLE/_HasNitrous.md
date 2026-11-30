---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _HAS_NITROUS

```c
// 0xCAC43A3DF62352DD
BOOL _HAS_NITROUS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88170",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: component 0x12 (1450572a0) capacity +0xa8 > 0; 0xF8608BD96BB7A1E7 (SET_M..SET_PA range) sets +0xa4 = fraction * +0xa8 and 0x6A3A984C13B3B0E7 (IS_J..IS_O range, where IS_NITROUS_ACTIVE sorts) reads +0xac; petrol tanks are a separate array (+0xc4); the script refills to 1.0 when false"
}
```
