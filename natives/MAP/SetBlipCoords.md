---
ns: MAP
confidence: verified-medium
---
## SET_BLIP_COORDS

```c
// 0x1DC2B631B0098B0A
BOOL SET_BLIP_COORDS(Blip blip, Vector3 coords);
```

Moves an existing blip to new world coordinates.

Tested in the game on build 1.0.2.1 from a script fiber:
- `SET_BLIP_COORDS(0, {10.0, 20.0, 30.0})` returned `false` without faulting.
- On a blip created with `BLIP_ADD_FOR_COORDS` (`35585`), `SET_BLIP_COORDS(blip, {-2234.606, -5562.638, 11.268})` returned `true` and `GET_BLIP_COORDS(blip)` immediately reported the new coordinates.

## Parameters
* **blip**: Blip handle to move.
* **coords**: New world coordinates for the blip.

## Return value
`true` if the blip was moved, `false` if the handle is invalid.

## Examples
Move an existing blip to a new position

```cpp
if (MAP::DOES_BLIP_EXIST(blip)) {
    MAP::SET_BLIP_COORDS(blip, Vector3{-2234.6f, -5562.6f, 11.3f});
}
```

## Research
```json
{
 "rva": "0x044C28C0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x4FF674F5E23D49CE (SET_BLIP_COORDS)"
}
```
