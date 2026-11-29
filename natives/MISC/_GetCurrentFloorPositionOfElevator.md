---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_FLOOR_POSITION_OF_ELEVATOR

```c
// 0x313893F4A8CE6F55
float _GET_CURRENT_FLOOR_POSITION_OF_ELEVATOR(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19640",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143c1ef00: elevator instance +0xb8 float (raw car floor position); _GET_CURRENT_FLOOR_OF_ELEVATOR (0x3E68, 143c1ef30) returns the same field truncated to int; scripts compare it with 0.0, 1.99, abs(x-9)>0.5; OF_ELEVATOR vocabulary, sorts between 0x3E68 and _GET_ELEVATOR_STATE"
}
```
