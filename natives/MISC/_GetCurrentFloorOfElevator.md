---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_FLOOR_OF_ELEVATOR

```c
// 0x3E6850828449100F
unsigned int _GET_CURRENT_FLOOR_OF_ELEVATOR(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C195E0",
 "calls": 135,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "elevator (141979c80) -> (int) float +0xb8, -1 if absent; +0xb8 is the car's floor position: 142bedc70 rounds it +-0.2 toward the destination while moving and 142bede50 compares it with the queued floor; the float twin 0x313893F4A8CE6F55 returns the raw +0xb8; scripts pass its result as the floor argument of 0xC2C63EA7453EAD41 and compare it with 0..9; vocabulary of shipped _GET_CAR_ENTITY_OF_ELEVA"
}
```
