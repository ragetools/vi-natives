---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPOT_LIGHT_INNER_ANGLE

```c
// 0x31E7474CF5A25DAC
float _GET_SPOT_LIGHT_INNER_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501D50",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(light) -> float radians: FUN_144516610 = light record +0x60 * 0.0174533; gamemodes shows it for light type 1 and clamps the value it sets through 0x7F915646B0FA53CA to be at least this one, so +0x60 is the inner cone angle; noun SPOT fits the type-1 cone and the bracket after GET_SCRIPT_AREAS_PLAYER_IS_IN"
}
```
